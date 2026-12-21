import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
import psutil
from threadpoolctl import threadpool_limits

from _common import ROOT, load_config
from moe_t4.cpu import bilinear_matmul
from moe_t4.factorization import (
    FactorizationError,
    FactorizationUnavailable,
    validate_rank49,
)


def main():
    parser = argparse.ArgumentParser(description="Sequential CPU MoE GEMM benchmark")
    parser.add_argument("--device", choices=("cpu",), default="cpu")
    parser.add_argument("--max-ram-gb", type=float, default=2)
    parser.add_argument("--seed", type=int, default=2026)
    args = parser.parse_args()
    if args.max_ram_gb <= 0:
        parser.error("--max-ram-gb must be positive")
    config = load_config(ROOT / "configs" / "default.yaml")
    try:
        factorization = validate_rank49(ROOT / config["experiment"]["factorization"])
    except (FactorizationError, FactorizationUnavailable) as error:
        print(f"BLOCKED: {error}", file=sys.stderr)
        return 2

    experiment = config["experiment"]
    output_file = ROOT / "results" / "benchmark.jsonl"
    output_file.parent.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(args.seed)
    process = psutil.Process()
    with output_file.open("w", encoding="utf-8") as results, threadpool_limits(limits=1):
        for m in experiment["dimensions_m"]:
            for operation, k, n in (
                ("gate_up", *experiment["gate_up"]),
                ("down", *experiment["down"]),
            ):
                estimated = (m * k + k * n + m * n) * 4 * 3
                if process.memory_info().rss + estimated > args.max_ram_gb * 2**30:
                    raise MemoryError(
                        f"Estimated buffers exceed --max-ram-gb={args.max_ram_gb}"
                    )
                a = rng.standard_normal((m, k), dtype=np.float32)
                b = rng.standard_normal((k, n), dtype=np.float32)
                started = time.perf_counter()
                reference = a @ b
                reference_seconds = time.perf_counter() - started
                result, stats = bilinear_matmul(
                    a,
                    b,
                    factorization,
                    tile_m=experiment["tile_m"],
                    tile_n=experiment["tile_n"],
                    tile_k=experiment["tile_k"],
                    max_ram_gb=args.max_ram_gb,
                    warn_ram_gb=experiment["warn_ram_gb"],
                )
                error = float(np.max(np.abs(reference - result)))
                record = {
                    "operation": operation,
                    "m": m,
                    "k": k,
                    "n": n,
                    "reference_seconds": reference_seconds,
                    "bilinear_seconds": (
                        stats.transform_seconds
                        + stats.product_seconds
                        + stats.reconstruction_seconds
                    ),
                    "transform_seconds": stats.transform_seconds,
                    "product_seconds": stats.product_seconds,
                    "reconstruction_seconds": stats.reconstruction_seconds,
                    "peak_rss_bytes": stats.peak_rss_bytes,
                    "max_absolute_error": error,
                    "device": "cpu",
                    "factorization_id": factorization.algorithm_id,
                    "energy_measured": False,
                }
                results.write(json.dumps(record) + "\n")
                results.flush()
                print(json.dumps(record))
                del a, b, reference, result
    print(f"Results: {output_file}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
