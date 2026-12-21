import argparse
import sys
from pathlib import Path

from _common import ROOT, load_config, write_json
from moe_t4.architecture import estimate_gemm


def main():
    parser = argparse.ArgumentParser(description="Run an idealized Roofline estimate")
    parser.add_argument("--config", type=Path, default=ROOT / "configs" / "default.yaml")
    parser.add_argument("--m", type=int, default=512)
    parser.add_argument("--operation", choices=("gate_up", "down"), default="gate_up")
    parser.add_argument("--output", type=Path, default=ROOT / "results" / "architecture.json")
    args = parser.parse_args()
    try:
        config = load_config(args.config)
        k, n = config["experiment"][args.operation]
        hardware = config["architecture"]
        estimate = estimate_gemm(
            args.m,
            k,
            n,
            sram_bytes=hardware["sram_bytes"],
            hbm_bandwidth_gb_s=hardware["hbm_bandwidth_gb_s"],
            sram_bandwidth_gb_s=hardware["sram_bandwidth_gb_s"],
            tensor_arrays=hardware["tensor_arrays"],
            array_m=hardware["array_m"],
            array_n=hardware["array_n"],
            frequency_ghz=hardware["frequency_ghz"],
            element_bytes=hardware["element_bytes"],
            macs_per_cycle=hardware["macs_per_cycle"],
        )
    except (KeyError, OSError, ValueError) as error:
        print(f"Configuration error: {error}", file=sys.stderr)
        return 2
    write_json(args.output, estimate.to_dict())
    print(f"Estimate only (not a physical measurement): {args.output}")
    print(f"Rank-49 product FLOPs: {estimate.rank49_product_flops:,}")
    print(f"Ideal temporary HBM traffic: {estimate.temporary_hbm_bytes_by_design} bytes")
    print(f"Roofline ceiling: {estimate.roofline_flop_per_second:.3e} FLOP/s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
