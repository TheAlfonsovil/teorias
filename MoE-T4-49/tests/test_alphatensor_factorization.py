from pathlib import Path

from moe_t4.exact_validator import (
    verify_bilinear_identity,
    verify_symmetrized_identity,
)
from moe_t4.factorization import validate_rank49
from moe_t4.loader import convert_symmetrized_matrices


def _canonical_symmetrized_rank64():
    rank = 64
    u = [[0] * rank for _ in range(16)]
    v = [[0] * rank for _ in range(16)]
    w = [[0] * rank for _ in range(16)]
    index = 0
    for i in range(4):
        for k in range(4):
            for j in range(4):
                u[i * 4 + j][index] = 1
                v[j * 4 + k][index] = 1
                w[k * 4 + i][index] = 1
                index += 1
    return tuple(map(tuple, u)), tuple(map(tuple, v)), tuple(map(tuple, w))


def test_alpha_tensor_convention_conversion_reorders_transposed_output():
    source_u, source_v, source_w = _canonical_symmetrized_rank64()
    verify_symmetrized_identity(source_u, source_v, source_w, block_size=4)
    converted_u, converted_v, converted_w = convert_symmetrized_matrices(
        source_u, source_v, source_w
    )
    verify_bilinear_identity(
        converted_u, converted_v, converted_w, block_size=4
    )


def test_published_candidate_is_provenanced_and_passes_both_exact_checks():
    path = Path(__file__).resolve().parents[1] / "data" / "alphatensor_t4_rank49.json"
    factorization = validate_rank49(path)
    assert factorization.algorithm_id == "alphatensor_14236_rank49_candidate_4"
    assert factorization.rank == 49
    assert len(factorization.source_u) == 16
    assert len(factorization.u) == 49
    assert factorization.provenance["candidate_index"] == 4
