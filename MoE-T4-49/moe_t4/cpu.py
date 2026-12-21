"""Tiled CPU execution of a supplied bilinear matrix-multiplication scheme."""

import os
import time
from dataclasses import dataclass

import numpy as np
import psutil

from .factorization import BilinearFactorization
from .precision import round_to_bf16


class MemoryBudgetExceeded(MemoryError):
    """Raised when the process RSS exceeds its configured experiment budget."""


@dataclass(frozen=True)
class ExecutionStats:
    transform_seconds: float
    product_seconds: float
    reconstruction_seconds: float
    peak_rss_bytes: int


def _check_memory(
    process, budget_bytes: int, warn_bytes: int, reserve_bytes: int = 0
) -> int:
    rss = process.memory_info().rss
    projected = rss + reserve_bytes
    if projected >= warn_bytes:
        print(f"RAM warning: projected process RSS is {projected / 2**30:.2f} GiB")
    if projected > budget_bytes:
        raise MemoryBudgetExceeded(
            f"Projected process RSS {projected / 2**30:.2f} GiB exceeds "
            f"the {budget_bytes / 2**30:.2f} GiB budget"
        )
    return rss


def bilinear_matmul(
    a: np.ndarray,
    b: np.ndarray,
    factorization: BilinearFactorization,
    *,
    tile_m: int = 16,
    tile_n: int = 16,
    tile_k: int = 32,
    max_ram_gb: float = 2,
    warn_ram_gb: float = 1,
    bf16_product_operands: bool = False,
):
    if a.ndim != 2 or b.ndim != 2 or a.shape[1] != b.shape[0]:
        raise ValueError("Inputs must be 2-D matrices with compatible dimensions")
    if any(dimension % 4 for dimension in (a.shape[0], a.shape[1], b.shape[1])):
        raise ValueError("All matrix dimensions must be divisible by 4")
    if min(tile_m, tile_n, tile_k) <= 0:
        raise ValueError("Tile dimensions must be positive")
    block_size = factorization.block_size
    if block_size != 4:
        raise ValueError("MoE-T4 CPU execution requires 4x4 factorization blocks")
    budget = int(max_ram_gb * 2**30)
    warning = int(warn_ram_gb * 2**30)
    process = psutil.Process(os.getpid())
    m_blocks = min(tile_m, a.shape[0] // block_size)
    n_blocks = min(tile_n, b.shape[1] // block_size)
    k_blocks = min(tile_k, a.shape[1] // block_size)
    output_bytes = a.shape[0] * b.shape[1] * np.dtype(np.float32).itemsize
    conversion_bytes = 0
    if a.dtype != np.float32:
        conversion_bytes += a.size * np.dtype(np.float32).itemsize
    if b.dtype != np.float32:
        conversion_bytes += b.size * np.dtype(np.float32).itemsize
    scratch_bytes = (
        2 * m_blocks * k_blocks
        + 2 * k_blocks * n_blocks
        + 18 * m_blocks * n_blocks
    ) * np.dtype(np.float32).itemsize
    peak_rss = _check_memory(
        process, budget, warning, output_bytes + conversion_bytes + scratch_bytes
    )
    a = np.asarray(a, dtype=np.float32)
    b = np.asarray(b, dtype=np.float32)
    output = np.zeros((a.shape[0], b.shape[1]), dtype=np.float32)
    transform_time = product_time = reconstruction_time = 0.0

    for m0 in range(0, a.shape[0], block_size * tile_m):
        m1 = min(m0 + block_size * tile_m, a.shape[0])
        m_blocks = (m1 - m0) // block_size
        for n0 in range(0, b.shape[1], block_size * tile_n):
            n1 = min(n0 + block_size * tile_n, b.shape[1])
            n_blocks = (n1 - n0) // block_size
            accumulators = [
                np.zeros((m_blocks, n_blocks), dtype=np.float32)
                for _ in range(block_size * block_size)
            ]
            for k0 in range(0, a.shape[1], block_size * tile_k):
                k1 = min(k0 + block_size * tile_k, a.shape[1])
                k_blocks = (k1 - k0) // block_size
                a_blocks = [
                    a[
                        m0 + (index // block_size) * m_blocks:
                        m0 + (index // block_size + 1) * m_blocks,
                        k0 + (index % block_size) * k_blocks:
                        k0 + (index % block_size + 1) * k_blocks,
                    ]
                    for index in range(block_size * block_size)
                ]
                b_blocks = [
                    b[
                        k0 + (index // block_size) * k_blocks:
                        k0 + (index // block_size + 1) * k_blocks,
                        n0 + (index % block_size) * n_blocks:
                        n0 + (index % block_size + 1) * n_blocks,
                    ]
                    for index in range(block_size * block_size)
                ]
                for rank_index in range(factorization.rank):
                    start = time.perf_counter()
                    x = None
                    for index, coefficient in enumerate(factorization.u[rank_index]):
                        if coefficient:
                            term = coefficient * a_blocks[index]
                            x = term.copy() if x is None else x + term
                    y = None
                    for index, coefficient in enumerate(factorization.v[rank_index]):
                        if coefficient:
                            term = coefficient * b_blocks[index]
                            y = term.copy() if y is None else y + term
                    transform_time += time.perf_counter() - start

                    start = time.perf_counter()
                    if bf16_product_operands:
                        x = round_to_bf16(x)
                        y = round_to_bf16(y)
                    product = x @ y
                    product_time += time.perf_counter() - start

                    start = time.perf_counter()
                    for output_index, coefficient_row in enumerate(factorization.w):
                        coefficient = coefficient_row[rank_index]
                        if coefficient:
                            accumulators[output_index] += coefficient * product
                    reconstruction_time += time.perf_counter() - start
                    del x, y, product
                    peak_rss = max(
                        peak_rss, _check_memory(process, budget, warning)
                    )

            for output_index, block in enumerate(accumulators):
                row, column = divmod(output_index, block_size)
                output[
                    m0 + row * m_blocks:m0 + (row + 1) * m_blocks,
                    n0 + column * n_blocks:n0 + (column + 1) * n_blocks,
                ] = block
            del accumulators

    stats = ExecutionStats(
        transform_seconds=transform_time,
        product_seconds=product_time,
        reconstruction_seconds=reconstruction_time,
        peak_rss_bytes=peak_rss,
    )
    return output, stats
