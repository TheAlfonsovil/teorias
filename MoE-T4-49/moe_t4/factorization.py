"""Data types and backwards-compatible exact validation entry points."""

from dataclasses import dataclass
from pathlib import Path


class FactorizationError(ValueError):
    """Raised when a factorization is malformed or fails exact verification."""


class FactorizationUnavailable(FileNotFoundError):
    """Raised when no source-verified factorization has been supplied."""


@dataclass(frozen=True)
class BilinearFactorization:
    algorithm_id: str
    source: str
    block_size: int
    rank: int
    u: tuple[tuple[int, ...], ...]
    v: tuple[tuple[int, ...], ...]
    w: tuple[tuple[int, ...], ...]
    source_u: tuple[tuple[int, ...], ...] | None = None
    source_v: tuple[tuple[int, ...], ...] | None = None
    source_w: tuple[tuple[int, ...], ...] | None = None
    provenance: dict | None = None


def verify_bilinear_identity(u, v, w, block_size: int) -> None:
    from .exact_validator import verify_bilinear_identity as verify

    verify(u, v, w, block_size)


def load_factorization(path: Path) -> BilinearFactorization:
    from .loader import load_factorization as load

    return load(path)


def validate_rank49(path: Path) -> BilinearFactorization:
    from .exact_validator import (
        verify_bilinear_identity as verify_converted,
        verify_symmetrized_identity as verify_source,
    )

    factorization = load_factorization(path)
    if factorization.source_u is None or factorization.source_v is None or factorization.source_w is None:
        raise FactorizationError("Source-convention matrices are required for verification")
    verify_source(
        factorization.source_u,
        factorization.source_v,
        factorization.source_w,
        factorization.block_size,
    )
    verify_converted(
        factorization.u,
        factorization.v,
        factorization.w,
        factorization.block_size,
    )
    return factorization
