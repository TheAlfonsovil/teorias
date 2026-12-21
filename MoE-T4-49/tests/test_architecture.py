from moe_t4.architecture import estimate_gemm


def test_roofline_and_zero_temporary_hbm_assumption():
    estimate = estimate_gemm(
        128,
        64,
        96,
        sram_bytes=98304,
        hbm_bandwidth_gb_s=800,
        sram_bandwidth_gb_s=20000,
        tensor_arrays=1,
        array_m=16,
        array_n=16,
        frequency_ghz=1.5,
        element_bytes=4,
        macs_per_cycle=1,
    )
    assert estimate.temporary_hbm_bytes_by_design == 0
    assert estimate.rank49_product_flops * 64 == estimate.standard_flops * 49
    assert estimate.roofline_flop_per_second <= estimate.compute_peak_flop_per_second
    assert estimate.transform_adds_dense_upper_bound > 0
    assert estimate.reconstruction_adds_dense_upper_bound > 0
    assert estimate.sram_traffic_bytes_dense_upper_bound > 0
    assert estimate.estimate_only
