"""Analytical cycle model for one MoE-T4-SC1 compute cluster."""

import argparse
import csv
import json
import math
import sys
from collections import deque
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

TASKS = (
    "gate_up_forward",
    "down_forward",
    "down_dactivation",
    "down_dweight",
    "gate_up_dactivation",
    "gate_up_dweight",
)


def simulate_rank_pipeline(transform_cycles, reconstruction_cycles, mac_cycles,
                           operand_slots=2, product_slots=2):
    """Simulate a vector engine overlapped with one serial MAC array."""
    count = len(mac_cycles)
    if not (len(transform_cycles) == len(reconstruction_cycles) == count):
        raise ValueError("Pipeline work arrays must have matching lengths")

    ready = {index for index, work in enumerate(transform_cycles) if work == 0}
    operand_slots_used = set()
    products_ready = deque()
    product_slots_used = 0
    next_transform = 0
    next_mac = 0
    completed_reconstructions = 0
    vector_job = None
    mac_job = None
    cycles = 0
    mac_busy = 0
    vector_busy = 0
    max_products_held = 0

    while completed_reconstructions < count:
        if (
            mac_job is None
            and next_mac < count
            and next_mac in ready
            and product_slots_used < product_slots
        ):
            rank = next_mac
            mac_job = [rank, mac_cycles[rank]]
            product_slots_used += 1
            next_mac += 1
            ready.remove(rank)

        if vector_job is None:
            while next_transform < count and transform_cycles[next_transform] == 0:
                ready.add(next_transform)
                next_transform += 1
            if (
                next_transform < count
                and next_transform <= next_mac + 1
                and len(operand_slots_used) < operand_slots
            ):
                rank = next_transform
                operand_slots_used.add(rank)
                vector_job = ["transform", rank, transform_cycles[rank]]
                next_transform += 1
            elif products_ready:
                vector_job = [
                    "reconstruct",
                    products_ready[0],
                    reconstruction_cycles[products_ready[0]],
                ]

        if mac_job is None and vector_job is None:
            raise RuntimeError("Deadlock in configured tile pipeline")

        if mac_job is not None:
            mac_job[1] -= 1
            mac_busy += 1
            if mac_job[1] == 0:
                rank = mac_job[0]
                operand_slots_used.remove(rank)
                products_ready.append(rank)
                mac_job = None
        if vector_job is not None:
            vector_job[2] -= 1
            vector_busy += 1
            if vector_job[2] == 0:
                kind, rank, _ = vector_job
                if kind == "transform":
                    ready.add(rank)
                else:
                    if products_ready[0] != rank:
                        raise RuntimeError("Product reconstruction order was violated")
                    products_ready.popleft()
                    product_slots_used -= 1
                    completed_reconstructions += 1
                vector_job = None

        max_products_held = max(max_products_held, product_slots_used)
        cycles += 1

    return {
        "cycles": cycles,
        "mac_busy_cycles": mac_busy,
        "vector_busy_cycles": vector_busy,
        "mac_utilization": mac_busy / cycles,
        "vector_utilization": vector_busy / cycles,
        "max_partial_products_held": max_products_held,
    }


def factor_work(factorization):
    u = factorization["U"]
    v = factorization["V"]
    w = factorization["W"]
    rank = len(u)
    transform_cycles = [
        sum(value != 0 for value in u[index])
        + sum(value != 0 for value in v[index])
        for index in range(rank)
    ]
    reconstruction_cycles = [
        sum(
            2 if abs(w[output][index]) == 2 else 1
            for output in range(16)
            if w[output][index] != 0
        )
        for index in range(rank)
    ]
    return transform_cycles, reconstruction_cycles


def _tile_transfer_cycles(byte_count, bus_bytes_per_cycle):
    return math.ceil(byte_count / bus_bytes_per_cycle)


def gemm_estimate(m, k, n, config, transform_cycles, reconstruction_cycles):
    if min(m, k, n) <= 0:
        raise ValueError("M, K, and N must be positive")
    datapath = config["datapath"]
    tile = config["tiles"]
    memory = config["memory_interface"]
    compute_clock_mhz = config["architecture"]["frequency_target_mhz"]
    dma_clock_mhz = memory["core_dma_clock_mhz"]
    if compute_clock_mhz != dma_clock_mhz:
        raise ValueError(
            "The cycle model currently requires matched compute and DMA clocks"
        )
    tm, tn, tk = (
        tile["transformed_m"],
        tile["transformed_n"],
        tile["transformed_k"],
    )
    gm = math.ceil(m / (4 * tm))
    gn = math.ceil(n / (4 * tn))
    gk = math.ceil(k / (4 * tk))
    output_tiles = gm * gn
    pipeline = simulate_rank_pipeline(
        transform_cycles,
        reconstruction_cycles,
        [tk] * len(transform_cycles),
        operand_slots=datapath["schedule"]["transformed_operand_slots"],
        product_slots=datapath["schedule"]["partial_product_slots"],
    )
    rank49_panel_cycles = pipeline["cycles"]
    standard_products = 64
    standard_panel_cycles = standard_products * tk + 1

    scalar_bytes = 4
    input_panel_bytes = 2 * 16 * tm * tk * scalar_bytes
    output_tile_bytes = 16 * tm * tn * scalar_bytes
    bus_bytes_per_cycle = memory["core_dma_width_bits"] // 8
    expected_bandwidth_gb_s = bus_bytes_per_cycle * dma_clock_mhz / 1000
    if not math.isclose(
        memory["modeled_core_bandwidth_gb_s"],
        expected_bandwidth_gb_s,
        rel_tol=1e-9,
    ):
        raise ValueError(
            "Configured core bandwidth must match bus width and DMA clock"
        )
    input_load_cycles = _tile_transfer_cycles(
        input_panel_bytes, bus_bytes_per_cycle
    )
    output_store_cycles = _tile_transfer_cycles(
        output_tile_bytes, bus_bytes_per_cycle
    )
    inter_panel_stall = max(0, input_load_cycles - rank49_panel_cycles)
    rank49_cycles_per_output_tile = (
        input_load_cycles
        + gk * rank49_panel_cycles
        + max(0, gk - 1) * inter_panel_stall
        + output_store_cycles
    )
    standard_cycles_per_output_tile = (
        input_load_cycles
        + gk * standard_panel_cycles
        + max(0, gk - 1) * max(0, input_load_cycles - standard_panel_cycles)
        + output_store_cycles
    )
    rank49_cycles = output_tiles * rank49_cycles_per_output_tile
    standard_cycles = output_tiles * standard_cycles_per_output_tile

    input_bytes = output_tiles * gk * input_panel_bytes
    output_bytes = output_tiles * output_tile_bytes
    traffic_bytes = input_bytes + output_bytes
    useful_flops = 2 * m * k * n
    padded_m = math.ceil(m / 4)
    padded_n = math.ceil(n / 4)
    padded_k = math.ceil(k / 4)
    padded_rank49_macs = 49 * padded_m * padded_n * padded_k
    issued_rank49_macs = output_tiles * gk * 49 * tm * tn * tk
    array_peak = (
        datapath["mac_array"]["fp32_macs_per_cycle"]
        * 2
        * compute_clock_mhz
        * 1e6
    )
    intensity = useful_flops / traffic_bytes
    memory_roof = intensity * memory["modeled_core_bandwidth_gb_s"] * 1e9
    return {
        "m": m,
        "k": k,
        "n": n,
        "output_tiles": output_tiles,
        "k_panels_per_output_tile": gk,
        "rank49_products": 49 * output_tiles * gk,
        "standard_products": standard_products * output_tiles * gk,
        "rank49_padded_scalar_macs": padded_rank49_macs,
        "rank49_issued_scalar_mac_slots": issued_rank49_macs,
        "transform_vector_cycles_per_k_panel": sum(transform_cycles),
        "reconstruction_vector_transactions_per_k_panel": sum(
            reconstruction_cycles
        ),
        "rank49_compute_cycles_per_k_panel": rank49_panel_cycles,
        "rank49_mac_busy_cycles_per_k_panel": pipeline["mac_busy_cycles"],
        "rank49_vector_busy_cycles_per_k_panel": pipeline["vector_busy_cycles"],
        "rank49_mac_array_utilization": pipeline["mac_utilization"],
        "rank49_vector_engine_utilization": pipeline["vector_utilization"],
        "rank49_max_partial_products_held": pipeline["max_partial_products_held"],
        "standard_compute_cycles_per_k_panel": standard_panel_cycles,
        "input_panel_bytes": input_panel_bytes,
        "input_dma_cycles_per_panel": input_load_cycles,
        "output_tile_bytes": output_tile_bytes,
        "output_dma_cycles_per_tile": output_store_cycles,
        "input_dma_read_bytes_total": input_bytes,
        "final_output_write_bytes_total": output_bytes,
        "total_external_bytes": traffic_bytes,
        "temporary_matrix_external_bytes": 0,
        "arithmetic_intensity_useful_flop_per_byte": intensity,
        "compute_peak_fp32_flop_per_second": array_peak,
        "memory_roofline_fp32_flop_per_second": memory_roof,
        "rank49_estimated_cycles": rank49_cycles,
        "standard_estimated_cycles": standard_cycles,
        "rank49_estimated_latency_seconds": (
            rank49_cycles / (compute_clock_mhz * 1e6)
        ),
        "standard_estimated_latency_seconds": (
            standard_cycles / (compute_clock_mhz * 1e6)
        ),
        "estimated_cycle_speedup_vs_same_array": standard_cycles / rank49_cycles,
        "rank49_useful_flop_per_second": (
            useful_flops
            / (rank49_cycles / (compute_clock_mhz * 1e6))
        ),
        "estimate_only": True,
    }


def workload_shapes(m, config):
    gu_k, gu_n = config["moe_workload"]["gate_up"]["k"], config["moe_workload"]["gate_up"]["n"]
    down_k, down_n = config["moe_workload"]["down"]["k"], config["moe_workload"]["down"]["n"]
    return {
        "gate_up_forward": (m, gu_k, gu_n),
        "down_forward": (m, down_k, down_n),
        "down_dactivation": (m, down_n, down_k),
        "down_dweight": (down_k, m, down_n),
        "gate_up_dactivation": (m, gu_n, gu_k),
        "gate_up_dweight": (gu_k, m, gu_n),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--config",
        type=Path,
        default=Path(__file__).with_name("architecture_spec.yaml"),
    )
    parser.add_argument("--factorization", type=Path)
    parser.add_argument("--output", type=Path, default=ROOT / "results" / "timing_model.csv")
    args = parser.parse_args()
    config = yaml.safe_load(args.config.read_text(encoding="utf-8"))
    factor_path = args.factorization or (
        ROOT / "data" / "alphatensor_t4_rank49.json"
    )
    factorization = json.loads(factor_path.read_text(encoding="utf-8"))
    transform, reconstruction = factor_work(factorization)
    rows = []
    for token_count in config["moe_workload"]["modeled_token_counts"]:
        for task, shape in workload_shapes(token_count, config).items():
            rows.append(
                {
                    "task": task,
                    "tokens": token_count,
                    **gemm_estimate(*shape, config, transform, reconstruction),
                }
            )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"Analytical cycle-model rows: {len(rows)}")
    print(f"Rank-49 panel cycles: {rows[0]['rank49_compute_cycles_per_k_panel']}")
    print(
        f"Same-array standard panel cycles: "
        f"{rows[0]['standard_compute_cycles_per_k_panel']}"
    )
    print(f"Results: {args.output}")
    print("Caution: these are model estimates, not RTL, FPGA, or silicon timings.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
