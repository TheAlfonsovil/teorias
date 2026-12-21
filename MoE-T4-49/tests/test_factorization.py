import numpy as np
import pytest

from moe_t4.cpu import bilinear_matmul
from moe_t4.factorization import (
    BilinearFactorization,
    FactorizationError,
    verify_bilinear_identity,
)
from moe_t4.cpu import MemoryBudgetExceeded


def test_exact_scalar_multiplication_identity():
    verify_bilinear_identity(((1,),), ((1,),), ((1,),), block_size=1)


def test_rejects_non_multiplication_scalar_identity():
    with pytest.raises(FactorizationError, match="identity mismatch"):
        verify_bilinear_identity(((2,),), ((1,),), ((1,),), block_size=1)


def test_rejects_wrong_coefficient_shape():
    with pytest.raises(FactorizationError, match="rows must have"):
        verify_bilinear_identity(((1, 0),), ((1,),), ((1,),), block_size=1)


def test_tiled_executor_with_test_only_canonical_rank64():
    # This fixture checks the executor only; it is not the proposed rank-49 algorithm.
    u = [[0] * 16 for _ in range(64)]
    v = [[0] * 16 for _ in range(64)]
    w = [[0] * 64 for _ in range(16)]
    rank = 0
    for row in range(4):
        for column in range(4):
            output_index = row * 4 + column
            for inner in range(4):
                u[rank][row * 4 + inner] = 1
                v[rank][inner * 4 + column] = 1
                w[output_index][rank] = 1
                rank += 1
    factor = BilinearFactorization(
        algorithm_id="test-only-canonical-rank64",
        source="unit-test fixture, not a published rank-49 factorization",
        block_size=4,
        rank=64,
        u=tuple(map(tuple, u)),
        v=tuple(map(tuple, v)),
        w=tuple(map(tuple, w)),
    )
    a = np.arange(64, dtype="float32").reshape(8, 8)
    b = np.eye(8, dtype="float32")
    result, _ = bilinear_matmul(
        a, b, factor, tile_m=1, tile_n=1, tile_k=1, max_ram_gb=1
    )
    assert np.array_equal(result, a @ b)


def test_tiled_executor_checks_budget_before_output_allocation():
    factor = BilinearFactorization(
        algorithm_id="test-only",
        source="unit-test",
        block_size=4,
        rank=1,
        u=((1,) + (0,) * 15,),
        v=((1,) + (0,) * 15,),
        w=((1,),) + ((0,),) * 15,
    )
    with pytest.raises(MemoryBudgetExceeded, match="exceeds"):
        bilinear_matmul(
            np.ones((4, 4), dtype=np.float32),
            np.ones((4, 4), dtype=np.float32),
            factor,
            max_ram_gb=1e-6,
        )
