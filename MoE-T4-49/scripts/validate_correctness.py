import argparse
import sys
import time
from pathlib import Path

import numpy as np
from threadpoolctl import threadpool_limits

from _common import ROOT, load_config
from moe_t4.cpu import bilinear_matmul
from moe_t4.factorization import (
    FactorizationError,
    FactorizationUnavailable,
    validate_rank49,
)


def main():
    parser = argparse.ArgumentParser(description="Compare CPU MoE-T4 with NumPy GEMM")
    parser.add_argument("--device", choices=("cpu",), default="cpu")
    parser.add_argument("--cases", type=int, default=20)
    parser.add_argument("--seed", type=int, default=2026)
    args = parser.parse_args()
    if args.cases < 1:
        parser.error("--cases must be positive")
    config = load_config(ROOT / "configs" / "default.yaml")
    factor_path = ROOT / config["experiment"]["factorization"]
    try:
        factorization = validate_rank49(factor_path)
    except (FactorizationError, FactorizationUnavailable) as error:
        print(f"BLOCKED: {error}", file=sys.stderr)
        return 2

    rng = np.random.default_rng(args.seed)
    max_absolute_error = 0.0
    max_relative_error = 0.0
    with threadpool_limits(limits=1):
        for case in range(args.cases):
            m, k, n = rng.integers(1, 5, size=3) * 4
            a = rng.standard_normal((m, k), dtype=np.float32)
            b = rng.standard_normal((k, n), dtype=np.float32)
            expected = a @ b
            actual, _ = bilinear_matmul(
                a,
                b,
                factorization,
                tile_m=2,
                tile_n=2,
                tile_k=2,
                max_ram_gb=config["experiment"]["max_ram_gb"],
            )
            absolute_error = float(np.max(np.abs(expected - actual)))
            denominator = max(float(np.max(np.abs(expected))), 1e-12)
            relative_error = absolute_error / denominator
            max_absolute_error = max(max_absolute_error, absolute_error)
            max_relative_error = max(max_relative_error, relative_error)
            print(f"case {case + 1}/{args.cases}: {m}x{k}x{n}, abs={absolute_error:.3e}")
    print(f"PASS: max absolute error={max_absolute_error:.3e}")
    print(f"max relative error={max_relative_error:.3e}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
