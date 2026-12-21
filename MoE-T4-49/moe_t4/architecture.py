"""Idealized traffic and Roofline estimates; not physical measurements."""

from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class ArchitectureEstimate:
    m: int
    k: int
    n: int
    standard_flops: int
    rank49_product_flops: int
    transform_adds_dense_upper_bound: int
    reconstruction_adds_dense_upper_bound: int
    total_estimated_flops: int
    input_output_bytes_ideal: int
    sram_traffic_bytes_dense_upper_bound: int
    arithmetic_intensity_flop_per_byte: float
    compute_peak_flop_per_second: float
    memory_roof_flop_per_second: float
    sram_roof_flop_per_second: float
    roofline_flop_per_second: float
    theoretical_array_occupancy: float
    sram_bytes: int
    temporary_hbm_bytes_by_design: int
    estimate_only: bool = True

    def to_dict(self):
        return asdict(self)


def estimate_gemm(
    m: int,
    k: int,
    n: int,
    *,
    sram_bytes: int,
    hbm_bandwidth_gb_s: float,
    sram_bandwidth_gb_s: float,
    tensor_arrays: int,
    array_m: int,
    array_n: int,
    frequency_ghz: float,
    element_bytes: int,
    macs_per_cycle: int,
):
    if min(m, k, n, sram_bytes, tensor_arrays, array_m, array_n, element_bytes) <= 0:
        raise ValueError("Dimensions and hardware parameters must be positive")
    if min(hbm_bandwidth_gb_s, sram_bandwidth_gb_s, frequency_ghz, macs_per_cycle) <= 0:
        raise ValueError("Bandwidth, frequency, and MAC rate must be positive")
    if any(dimension % 4 for dimension in (m, k, n)):
        raise ValueError("M, K, and N must be divisible by 4 for this model")

    standard_flops = 2 * m * k * n
    # Conventional 4x4 block multiplication has rank 64, not 16.
    rank49_flops = standard_flops * 49 // 64
    transform_adds = 49 * 15 * (m * k + k * n) // 16
    reconstruction_adds = 16 * 48 * m * n * k // 64
    total_flops = rank49_flops + transform_adds + reconstruction_adds
    traffic = (m * k + k * n + m * n) * element_bytes
    sram_traffic = element_bytes * (
        49 * (m * k + k * n)
        + 2 * 49 * (m * k + k * n) // 16
        + 2 * 49 * m * n * k // 64
        + 2 * 16 * m * n * k // 64
    )
    intensity = total_flops / traffic
    peak = (
        tensor_arrays * array_m * array_n * 2 * frequency_ghz * 1e9
        * macs_per_cycle
    )
    memory_roof = intensity * hbm_bandwidth_gb_s * 1e9
    sram_roof = total_flops / sram_traffic * sram_bandwidth_gb_s * 1e9
    tile_count = ((m + array_m - 1) // array_m) * ((n + array_n - 1) // array_n)
    edge_efficiency = (m * n) / (
        ((m + array_m - 1) // array_m * array_m)
        * ((n + array_n - 1) // array_n * array_n)
    )
    occupancy = min(1.0, tile_count / tensor_arrays) * edge_efficiency
    return ArchitectureEstimate(
        m=m,
        k=k,
        n=n,
        standard_flops=standard_flops,
        rank49_product_flops=rank49_flops,
        transform_adds_dense_upper_bound=transform_adds,
        reconstruction_adds_dense_upper_bound=reconstruction_adds,
        total_estimated_flops=total_flops,
        input_output_bytes_ideal=traffic,
        sram_traffic_bytes_dense_upper_bound=sram_traffic,
        arithmetic_intensity_flop_per_byte=intensity,
        compute_peak_flop_per_second=peak,
        memory_roof_flop_per_second=memory_roof,
        sram_roof_flop_per_second=sram_roof,
        roofline_flop_per_second=min(peak, memory_roof, sram_roof),
        theoretical_array_occupancy=occupancy,
        sram_bytes=sram_bytes,
        temporary_hbm_bytes_by_design=0,
    )
