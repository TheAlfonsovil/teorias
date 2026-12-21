import json
from pathlib import Path

from architecture.timing_model import (
    factor_work,
    gemm_estimate,
    simulate_rank_pipeline,
)


def _selected_factorization():
    path = Path(__file__).resolve().parents[1] / "data" / "alphatensor_t4_rank49.json"
    return json.loads(path.read_text(encoding="utf-8"))


def test_selected_factorization_pipeline_and_fair_standard_baseline():
    factorization = _selected_factorization()
    transforms, reconstruction = factor_work(factorization)
    pipeline = simulate_rank_pipeline(transforms, reconstruction, [16] * 49)
    assert sum(transforms) == 302
    assert sum(reconstruction) == 154
    assert pipeline["cycles"] == 794
    assert pipeline["max_partial_products_held"] <= 2


def test_tile_estimate_uses_49_over_64_and_preserves_input_traffic():
    factorization = _selected_factorization()
    transforms, reconstruction = factor_work(factorization)
    config = {
        "datapath": {
            "schedule": {
                "transformed_operand_slots": 2,
                "partial_product_slots": 2,
            },
            "mac_array": {"fp32_macs_per_cycle": 256},
        },
        "architecture": {"frequency_target_mhz": 100},
        "tiles": {
            "transformed_m": 16,
            "transformed_n": 16,
            "transformed_k": 16,
        },
        "memory_interface": {
            "core_dma_width_bits": 512,
            "core_dma_clock_mhz": 100,
            "modeled_core_bandwidth_gb_s": 6.4,
        },
    }
    estimate = gemm_estimate(512, 4096, 3072, config, transforms, reconstruction)
    assert estimate["rank49_products"] * 64 == estimate["standard_products"] * 49
    assert estimate["input_panel_bytes"] == 32 * 1024
    assert estimate["input_dma_cycles_per_panel"] == 512
    assert estimate["rank49_compute_cycles_per_k_panel"] == 794
    assert estimate["standard_compute_cycles_per_k_panel"] == 1025
    assert estimate["temporary_matrix_external_bytes"] == 0
    assert estimate["rank49_compute_cycles_per_k_panel"] < (
        estimate["standard_compute_cycles_per_k_panel"]
    )
