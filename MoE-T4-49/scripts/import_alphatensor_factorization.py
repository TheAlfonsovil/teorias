import argparse
import csv
import hashlib
import json
import sys
import tempfile
from pathlib import Path

import numpy as np

from _common import ROOT
from moe_t4.exact_validator import (
    verify_bilinear_identity,
    verify_symmetrized_identity,
)
from moe_t4.factorization import validate_rank49
from moe_t4.loader import (
    ARCHIVE_PATH,
    ARCHIVE_SHA256,
    ATTRIBUTION,
    COMMIT,
    LICENSE,
    REPOSITORY,
    convert_symmetrized_matrices,
    read_official_archive,
)


def _candidate_metrics(factorizations):
    absolute = np.abs(factorizations)
    nonzero_counts = np.count_nonzero(factorizations, axis=(1, 3))
    max_coefficients = absolute.max(axis=(1, 2, 3))
    costs = np.zeros(int(max_coefficients.max()) + 1, dtype=np.int64)
    for value in range(2, len(costs)):
        costs[value] = value.bit_length() - 1 + value.bit_count() - 1
    scalar_costs = costs[absolute]

    u = factorizations[:, :, 0, :]
    v = factorizations[:, :, 1, :]
    w = factorizations[:, :, 2, :]
    transform_adds = (
        np.maximum(np.count_nonzero(u, axis=2) - 1, 0).sum(axis=1)
        + np.maximum(np.count_nonzero(v, axis=2) - 1, 0).sum(axis=1)
        + scalar_costs[:, :, 0, :].sum(axis=(1, 2))
        + scalar_costs[:, :, 1, :].sum(axis=(1, 2))
    )
    reconstruction_adds = (
        np.maximum(np.count_nonzero(w, axis=1) - 1, 0).sum(axis=1)
        + scalar_costs[:, :, 2, :].sum(axis=(1, 2))
    )
    total_adds = transform_adds + reconstruction_adds
    return {
        "nonzero_counts": nonzero_counts,
        "max_coefficients": max_coefficients,
        "transform_adds": transform_adds,
        "reconstruction_adds": reconstruction_adds,
        "total_adds": total_adds,
    }


def _select_candidate(metrics):
    count = len(metrics["total_adds"])
    indices = np.arange(count)
    order = np.lexsort(
        (
            indices,
            metrics["max_coefficients"],
            metrics["reconstruction_adds"],
            metrics["total_adds"],
            metrics["nonzero_counts"].sum(axis=1),
        )
    )
    return int(order[0])


def _canonical_hash(matrices):
    encoded = json.dumps(matrices, separators=(",", ":"), ensure_ascii=True)
    return hashlib.sha256(encoded.encode("ascii")).hexdigest()


def _build_factorization(candidate, index, metrics):
    source_u = candidate[:, 0, :].T.tolist()
    source_v = candidate[:, 1, :].T.tolist()
    source_w = candidate[:, 2, :].T.tolist()
    converted_u, converted_v, converted_w = convert_symmetrized_matrices(
        source_u, source_v, source_w
    )
    originals = {"U": source_u, "V": source_v, "W": source_w}
    converted = {
        "U": [list(row) for row in converted_u],
        "V": [list(row) for row in converted_v],
        "W": [list(row) for row in converted_w],
    }

    verify_symmetrized_identity(source_u, source_v, source_w, block_size=4)
    verify_bilinear_identity(converted_u, converted_v, converted_w, block_size=4)

    counts = metrics["nonzero_counts"][index]
    return {
        "algorithm_id": f"alphatensor_14236_rank49_candidate_{index}",
        "source": f"{REPOSITORY}/blob/{COMMIT}/{ARCHIVE_PATH}",
        "block_size": 4,
        "rank": 49,
        "coefficient_domain": "integer",
        "provenance": {
            "repository": REPOSITORY,
            "repository_commit": COMMIT,
            "source_archive_path": ARCHIVE_PATH,
            "source_archive_url": (
                f"https://raw.githubusercontent.com/google-deepmind/alphatensor/"
                f"{COMMIT}/{ARCHIVE_PATH}"
            ),
            "source_archive_sha256": ARCHIVE_SHA256,
            "candidate_index": index,
            "source_matrices_sha256": _canonical_hash(originals),
            "converted_matrices_sha256": _canonical_hash(converted),
            "license": LICENSE,
            "attribution": ATTRIBUTION,
            "paper": (
                "Fawzi et al., Nature 610 (2022), "
                "https://doi.org/10.1038/s41586-022-05172-4"
            ),
            "source_notebook": (
                f"{REPOSITORY}/blob/{COMMIT}/"
                "nonequivalence/inspect_factorizations_notebook.ipynb"
            ),
        },
        "source_convention": {
            "tensor_operation": "A, B -> (A @ B).T",
            "source_shapes": {"U": [16, 49], "V": [16, 49], "W": [16, 49]},
            "flattening": {
                "u_input": "i*4+j",
                "v_input": "j*4+k",
                "w_output_transposed": "k*4+i",
            },
        },
        "conversion": {
            "U": "transpose source U from [16,49] to [49,16]",
            "V": "transpose source V from [16,49] to [49,16]",
            "W": (
                "for conventional output index i*4+k, take source row k*4+i"
            ),
            "target_operation": "C = A @ B",
        },
        "selection_metrics": {
            "selection_population": 14236,
            "candidate_metric_ranges": {
                "total_nonzeros": [
                    int(metrics["nonzero_counts"].sum(axis=1).min()),
                    int(metrics["nonzero_counts"].sum(axis=1).max()),
                ],
                "estimated_total_add_sub": [
                    int(metrics["total_adds"].min()),
                    int(metrics["total_adds"].max()),
                ],
                "estimated_reconstruction_add_sub": [
                    int(metrics["reconstruction_adds"].min()),
                    int(metrics["reconstruction_adds"].max()),
                ],
                "maximum_coefficient_magnitude": [
                    int(metrics["max_coefficients"].min()),
                    int(metrics["max_coefficients"].max()),
                ],
            },
            "selection_rule": (
                "lexicographic minimum: total nonzeros, estimated additions/"
                "subtractions, reconstruction additions/subtractions, "
                "maximum coefficient magnitude, archive index"
            ),
            "nonzero_coefficients": {
                "U": int(counts[0]),
                "V": int(counts[1]),
                "W": int(counts[2]),
            },
            "maximum_coefficient_magnitude": int(
                metrics["max_coefficients"][index]
            ),
            "estimated_transform_add_sub": int(
                metrics["transform_adds"][index]
            ),
            "estimated_reconstruction_add_sub": int(
                metrics["reconstruction_adds"][index]
            ),
            "estimated_total_add_sub": int(metrics["total_adds"][index]),
            "estimate_method": (
                "Each nonzero integer coefficient is formed by a binary "
                "addition chain; terms in each linear form are then combined "
                "without common-subexpression reuse. Signs are free. This is "
                "an operation-count estimate, not a measured runtime."
            ),
            "temporary_sram_working_set_bytes_estimate": 93 * 1024,
            "sram_target_bytes": 96 * 1024,
            "temporary_hbm_bytes_by_design": 0,
        },
        "source_matrices": originals,
        "converted_matrices": converted,
        "U": converted["U"],
        "V": converted["V"],
        "W": converted["W"],
    }


def _write_candidate_metrics(path, metrics):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(
            [
                "candidate_index",
                "nnz_U",
                "nnz_V",
                "nnz_W",
                "total_nnz",
                "max_abs_coefficient",
                "transform_add_sub",
                "reconstruction_add_sub",
                "total_add_sub",
                "temporary_sram_working_set_bytes_estimate",
            ]
        )
        for index in range(len(metrics["total_adds"])):
            counts = metrics["nonzero_counts"][index]
            writer.writerow(
                [
                    index,
                    int(counts[0]),
                    int(counts[1]),
                    int(counts[2]),
                    int(counts.sum()),
                    int(metrics["max_coefficients"][index]),
                    int(metrics["transform_adds"][index]),
                    int(metrics["reconstruction_adds"][index]),
                    int(metrics["total_adds"][index]),
                    93 * 1024,
                ]
            )


def main():
    parser = argparse.ArgumentParser(
        description="Select, convert, and exactly verify an official AlphaTensor rank-49 factorization"
    )
    parser.add_argument(
        "--archive",
        type=Path,
        help="Use a local copy of the pinned official NPZ instead of downloading it",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "data" / "alphatensor_t4_rank49.json",
    )
    parser.add_argument(
        "--metrics-csv",
        type=Path,
        default=ROOT / "results" / "alphatensor_candidate_metrics.csv",
    )
    args = parser.parse_args()
    try:
        candidates, _ = read_official_archive(args.archive)
        metrics = _candidate_metrics(candidates)
        selected = _select_candidate(metrics)
        result = _build_factorization(candidates[selected], selected, metrics)
        _write_candidate_metrics(args.metrics_csv, metrics)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(
            "w",
            encoding="utf-8",
            dir=args.output.parent,
            suffix=".tmp",
            delete=False,
        ) as file:
            temporary_path = Path(file.name)
            json.dump(result, file, indent=2)
            file.write("\n")
        try:
            verified = validate_rank49(temporary_path)
            temporary_path.replace(args.output)
        finally:
            temporary_path.unlink(missing_ok=True)
    except (OSError, ValueError) as error:
        print(f"IMPORT FAILED: {error}", file=sys.stderr)
        return 2

    output_hash = hashlib.sha256(args.output.read_bytes()).hexdigest()
    print("FACTORIZATION FOUND: TRUE")
    print("SOURCE PROVENANCE VERIFIED: TRUE")
    print("ORIGINAL TENSOR IDENTITY: PASS")
    print("CONVERTED TENSOR IDENTITY: PASS")
    print(f"RANK: {verified.rank}")
    print(f"BLOCK SIZE: {verified.block_size}")
    print(f"CANDIDATE INDEX: {selected}")
    print(
        "METRICS: "
        + json.dumps(result["selection_metrics"]["nonzero_coefficients"])
        + f", max|coefficient|={result['selection_metrics']['maximum_coefficient_magnitude']}, "
        + f"estimated add/sub={result['selection_metrics']['estimated_total_add_sub']}"
    )
    print(f"SOURCE ARCHIVE SHA256: {ARCHIVE_SHA256}")
    print(f"FACTOR JSON SHA256: {output_hash}")
    print(f"CANDIDATE METRICS CSV: {args.metrics_csv}")
    print(f"OUTPUT: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
