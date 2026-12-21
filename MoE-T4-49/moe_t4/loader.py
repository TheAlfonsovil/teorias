"""Pinned AlphaTensor archive access and verified JSON factorization loading."""

import hashlib
import io
import json
import urllib.request
from pathlib import Path

import numpy as np

from .factorization import (
    BilinearFactorization,
    FactorizationError,
    FactorizationUnavailable,
)

REPOSITORY = "https://github.com/google-deepmind/alphatensor"
COMMIT = "1949163da3bef7e3eb268a3ac015fd1c2dbfc767"
ARCHIVE_PATH = "nonequivalence/alphatensor_14236_factorizations.npz"
ARCHIVE_SHA256 = "15d27e300a68868710c2f5824f7987b10e004c6d7de6a3e65ae35caf42ed06a3"
SOURCE_MATRICES_SHA256 = "8851685d42fa40e3d94dcfa55fc6e1908da698ffe61bbab0e06a2c1301d8cd70"
LICENSE = "CC-BY-4.0"
ATTRIBUTION = (
    "Copyright 2022 DeepMind Technologies Limited. AlphaTensor data, "
    "licensed under Creative Commons Attribution 4.0 International."
)
FACTOR_SHAPE = (16, 49)


def _matrix(value, rows: int, columns: int, name: str):
    if not isinstance(value, list) or len(value) != rows:
        raise FactorizationError(f"{name} must have {rows} rows")
    result = []
    for index, row in enumerate(value):
        if not isinstance(row, list) or len(row) != columns:
            raise FactorizationError(f"{name}[{index}] must have {columns} columns")
        if any(type(item) is not int for item in row):
            raise FactorizationError(f"{name} coefficients must be integers")
        result.append(tuple(row))
    return tuple(result)


def _canonical_sha256(matrices: dict) -> str:
    payload = json.dumps(matrices, separators=(",", ":"), ensure_ascii=True)
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


def transpose(matrix):
    return tuple(tuple(matrix[row][column] for row in range(len(matrix))) for column in range(len(matrix[0])))


def convert_symmetrized_matrices(source_u, source_v, source_w, block_size: int = 4):
    """Convert source [16,49] factors to conventional output C=A@B."""
    square = block_size * block_size
    if len(source_u) != square or len(source_v) != square or len(source_w) != square:
        raise FactorizationError("AlphaTensor source factors must each have 16 rows")
    rank = len(source_u[0])
    for name, matrix in (("U", source_u), ("V", source_v), ("W", source_w)):
        if rank == 0 or any(len(row) != rank for row in matrix):
            raise FactorizationError(f"Source {name} rows must have the same nonzero rank")
        if any(type(value) is not int for row in matrix for value in row):
            raise FactorizationError(f"Source {name} coefficients must be integers")

    converted_u = transpose(source_u)
    converted_v = transpose(source_v)
    converted_w = tuple(
        tuple(source_w[source_column * block_size + source_row][r] for r in range(rank))
        for source_row in range(block_size)
        for source_column in range(block_size)
    )
    return converted_u, converted_v, converted_w


def load_factorization(path: Path) -> BilinearFactorization:
    if not path.is_file():
        raise FactorizationUnavailable(f"Missing factorization file: {path}")
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise FactorizationError(f"Cannot read factorization JSON: {error}") from error
    if not isinstance(raw, dict):
        raise FactorizationError("Factorization JSON must contain an object")

    provenance = raw.get("provenance")
    if not isinstance(provenance, dict):
        raise FactorizationError("Missing AlphaTensor provenance")
    if provenance.get("repository_commit") != COMMIT:
        raise FactorizationError("Unexpected AlphaTensor repository commit")
    if provenance.get("source_archive_sha256") != ARCHIVE_SHA256:
        raise FactorizationError("Unexpected source archive SHA256")
    if provenance.get("license") != LICENSE:
        raise FactorizationError("Expected the source data's CC-BY-4.0 license")
    if provenance.get("source_matrices_sha256") != SOURCE_MATRICES_SHA256:
        raise FactorizationError("Unexpected selected source-matrix SHA256")
    if provenance.get("candidate_index") != 4:
        raise FactorizationError("Unexpected source candidate index")
    if provenance.get("repository") != REPOSITORY:
        raise FactorizationError("Unexpected source repository")
    expected_archive_url = (
        f"https://raw.githubusercontent.com/google-deepmind/alphatensor/"
        f"{COMMIT}/{ARCHIVE_PATH}"
    )
    if provenance.get("source_archive_path") != ARCHIVE_PATH:
        raise FactorizationError("Unexpected source archive path")
    if provenance.get("source_archive_url") != expected_archive_url:
        raise FactorizationError("Unexpected source archive URL")
    if provenance.get("attribution") != ATTRIBUTION:
        raise FactorizationError("AlphaTensor attribution is missing or incorrect")
    expected_notebook = (
        f"{REPOSITORY}/blob/{COMMIT}/"
        "nonequivalence/inspect_factorizations_notebook.ipynb"
    )
    if provenance.get("source_notebook") != expected_notebook:
        raise FactorizationError("Unexpected source-convention notebook URL")

    source = raw.get("source")
    if source != f"{REPOSITORY}/blob/{COMMIT}/{ARCHIVE_PATH}":
        raise FactorizationError("Source URL does not match the pinned official archive")
    source_matrices = raw.get("source_matrices")
    converted = raw.get("converted_matrices")
    if not isinstance(source_matrices, dict) or not isinstance(converted, dict):
        raise FactorizationError("Both original and converted matrices are required")

    source_u = _matrix(source_matrices.get("U"), 16, 49, "source U")
    source_v = _matrix(source_matrices.get("V"), 16, 49, "source V")
    source_w = _matrix(source_matrices.get("W"), 16, 49, "source W")
    converted_u = _matrix(converted.get("U"), 49, 16, "U")
    converted_v = _matrix(converted.get("V"), 49, 16, "V")
    converted_w = _matrix(converted.get("W"), 16, 49, "W")

    originals_json = {
        "U": [list(row) for row in source_u],
        "V": [list(row) for row in source_v],
        "W": [list(row) for row in source_w],
    }
    if _canonical_sha256(originals_json) != provenance["source_matrices_sha256"]:
        raise FactorizationError("Source matrix content checksum mismatch")
    converted_json = {
        "U": [list(row) for row in converted_u],
        "V": [list(row) for row in converted_v],
        "W": [list(row) for row in converted_w],
    }
    if _canonical_sha256(converted_json) != provenance.get(
        "converted_matrices_sha256"
    ):
        raise FactorizationError("Converted matrix content checksum mismatch")
    expected_u, expected_v, expected_w = convert_symmetrized_matrices(
        source_u, source_v, source_w
    )
    if (converted_u, converted_v, converted_w) != (expected_u, expected_v, expected_w):
        raise FactorizationError("Converted matrices do not match the documented index mapping")

    algorithm_id = raw.get("algorithm_id")
    if algorithm_id != "alphatensor_14236_rank49_candidate_4":
        raise FactorizationError("Unexpected factorization identifier")
    if raw.get("block_size") != 4 or raw.get("rank") != 49:
        raise FactorizationError("Expected a 4x4 rank-49 factorization")
    if raw.get("coefficient_domain") != "integer":
        raise FactorizationError("Exact integer coefficients are required")
    if provenance.get("paper") != (
        "Fawzi et al., Nature 610 (2022), "
        "https://doi.org/10.1038/s41586-022-05172-4"
    ):
        raise FactorizationError("Missing or incorrect paper attribution")

    return BilinearFactorization(
        algorithm_id=algorithm_id,
        source=source,
        block_size=4,
        rank=49,
        u=converted_u,
        v=converted_v,
        w=converted_w,
        source_u=source_u,
        source_v=source_v,
        source_w=source_w,
        provenance=provenance,
    )


def read_official_archive(path: Path | None = None) -> tuple[np.ndarray, bytes]:
    if path is None:
        url = f"https://raw.githubusercontent.com/google-deepmind/alphatensor/{COMMIT}/{ARCHIVE_PATH}"
        try:
            with urllib.request.urlopen(url, timeout=60) as response:
                data = response.read()
        except OSError as error:
            raise FactorizationUnavailable(f"Cannot download pinned AlphaTensor archive: {error}") from error
    else:
        try:
            data = path.read_bytes()
        except OSError as error:
            raise FactorizationUnavailable(f"Cannot read source archive {path}: {error}") from error

    actual_hash = hashlib.sha256(data).hexdigest()
    if actual_hash != ARCHIVE_SHA256:
        raise FactorizationError(
            f"Source archive SHA256 mismatch: expected {ARCHIVE_SHA256}, got {actual_hash}"
        )
    try:
        archive = np.load(io.BytesIO(data), allow_pickle=False)
        if archive.files != ["factorizations"]:
            raise FactorizationError("Unexpected NPZ contents")
        factorizations = archive["factorizations"]
    except (ValueError, OSError) as error:
        raise FactorizationError(f"Cannot safely load numeric factorization archive: {error}") from error
    if factorizations.shape != (14236, 49, 3, 16):
        raise FactorizationError(
            f"Unexpected candidate array shape: {factorizations.shape}"
        )
    if factorizations.dtype.kind not in "iu":
        raise FactorizationError("The published coefficients must be integer arrays")
    archive.close()
    return factorizations, data
