import argparse
import json
import sys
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
from moe_t4.precision import round_to_bf16


def _error_metrics(actual, reference, a, b):
    error_norm = np.linalg.norm(
        actual.astype(np.float64) - reference.astype(np.float64)
    )
    reference_norm = np.linalg.norm(reference.astype(np.float64))
    input_scale = (
        np.linalg.norm(a.astype(np.float64)) * np.linalg.norm(b.astype(np.float64))
    )
    output_relative = (
        float(error_norm / reference_norm)
        if reference_norm > max(input_scale, 1e-30) * 1e-12
        else None
    )
    normalized_to_input = (
        float(error_norm / input_scale) if input_scale else float(error_norm)
    )
    return output_relative, normalized_to_input


def main():
    parser = argparse.ArgumentParser(
        description="Probe BF16 input and BF16 product-operand error on small CPU cases"
    )
    parser.add_argument("--cases", type=int, default=24)
    parser.add_argument("--seed", type=int, default=2026)
    parser.add_argument("--output", type=Path, default=ROOT / "results" / "precision.json")
    args = parser.parse_args()
    if args.cases < 1:
        parser.error("--cases must be positive")

    config = load_config(ROOT / "configs" / "default.yaml")
    try:
        factorization = validate_rank49(
            ROOT / config["experiment"]["factorization"]
        )
    except (FactorizationError, FactorizationUnavailable) as error:
        print(f"BLOCKED: {error}", file=sys.stderr)
        return 2

    rng = np.random.default_rng(args.seed)
    records = []
    with threadpool_limits(limits=1):
        for case in range(args.cases):
            scale = (0.01, 1.0, 100.0)[case % 3]
            a = (rng.standard_normal((16, 16), dtype=np.float32) * scale).astype(
                np.float32
            )
            b = (rng.standard_normal((16, 16), dtype=np.float32) / scale).astype(
                np.float32
            )
            if case % 4 == 3:
                a[:, 1::2] = -a[:, ::2][:, : a[:, 1::2].shape[1]]
                b[1::2, :] = b[::2, :][: b[1::2, :].shape[0], :]

            a_bf16 = round_to_bf16(a)
            b_bf16 = round_to_bf16(b)
            fp32_reference = a @ b
            input_bf16_reference = (
                a_bf16.astype(np.float64) @ b_bf16.astype(np.float64)
            ).astype(np.float32)
            actual, _ = bilinear_matmul(
                a_bf16,
                b_bf16,
                factorization,
                tile_m=4,
                tile_n=4,
                tile_k=4,
                max_ram_gb=config["experiment"]["max_ram_gb"],
                bf16_product_operands=True,
            )
            input_output_relative, input_normalized_error = _error_metrics(
                input_bf16_reference, fp32_reference, a, b
            )
            algorithm_output_relative, algorithm_normalized_error = _error_metrics(
                actual, input_bf16_reference, a_bf16, b_bf16
            )
            total_output_relative, total_normalized_error = _error_metrics(
                actual, fp32_reference, a, b
            )
            records.append(
                {
                    "case": case + 1,
                    "scale": scale,
                    "input_quantization_output_relative_error": input_output_relative,
                    "input_quantization_error_over_normA_normB": input_normalized_error,
                    "bilinear_output_relative_error_vs_bf16_reference": (
                        algorithm_output_relative
                    ),
                    "bilinear_error_over_normA_normB_vs_bf16_reference": (
                        algorithm_normalized_error
                    ),
                    "total_output_relative_error": total_output_relative,
                    "total_error_over_normA_normB": total_normalized_error,
                    "max_absolute_error_vs_bf16_reference": float(
                        np.max(np.abs(actual - input_bf16_reference))
                    ),
                }
            )
    summary = {
        "device": "cpu",
        "format_emulation": (
            "BF16 round-to-nearest-even inputs and transformed product operands; "
            "FP32 transform and accumulation"
        ),
        "factorization_id": factorization.algorithm_id,
        "cases": records,
        "max_total_error_over_normA_normB": max(
            row["total_error_over_normA_normB"]
            for row in records
        ),
        "max_algorithm_error_over_normA_normB": max(
            row["bilinear_error_over_normA_normB_vs_bf16_reference"]
            for row in records
        ),
        "ill_conditioned_output_relative_cases": sum(
            row["total_output_relative_error"] is None for row in records
        ),
        "qualification": (
            "Small synthetic probes only; not a model-quality or training-stability result."
        ),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(f"Precision probe results: {args.output}")
    print(
        "max total error / (||A||F ||B||F): "
        f"{summary['max_total_error_over_normA_normB']:.3e}"
    )
    print(
        "max bilinear-only error / (||A||F ||B||F): "
        f"{summary['max_algorithm_error_over_normA_normB']:.3e}"
    )
    print(summary["qualification"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
