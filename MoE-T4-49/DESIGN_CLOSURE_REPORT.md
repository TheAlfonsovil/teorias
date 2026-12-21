# MoE-T4-49 — Design Closure Report

**Revision:** SC1, single compute cluster  
**Status:** architecture specification and analytical model; **not RTL-closed,
not FPGA-validated, not an ASIC design**.

## 1. Decision summary

The algorithm is frozen to AlphaTensor's standard-arithmetic 4x4 rank-49
candidate 4, and its source and converted tensor identities pass exact integer
verification. A concrete single-cluster datapath, logical 128 KiB local-store
budget, tile schedule, and cycle model now exist.

The model predicts 794 cycles per rank-49 K panel versus 1,025 cycles for
ordinary 4x4 block multiplication on the same hypothetical 16x16 FP32 array.
For Gate+Up at `M_e=512`, that becomes a modeled 0.198 s versus 0.255 s
(1.286x) under the stated DMA and clock assumptions. This is **not** a
comparison against an optimized GPU Grouped GEMM and is not a measured
latency.

There are no power or energy measurements, no RTL, no selected FPGA board,
and no physical-design results. The project's 10% latency and 5% energy targets
are therefore not yet passed. The appropriate next technical gate is an
FPGA-first prototype with a named board and measured end-to-end memory
bandwidth, subject to owner approval and resource feasibility.

## 2. Evidence and maturity

| Claim | Evidence/status | Classification |
|---|---|---|
| Authentic rank-49 source | Pinned AlphaTensor archive and commit recorded in `FACTORIZATION.md` | Provenance |
| Original and converted tensor identities | Every tensor coefficient checked with integer arithmetic; both PASS | Exact mathematical verification |
| CPU functional correctness | 20 small randomized cases; max absolute error `5.722e-06`, max relative error `5.823e-07` | Measured CPU result |
| Existing automated tests | `python -m pytest -q`: 10 passed | Software test result |
| BF16 numerical behavior | 24 small synthetic probes; max error normalized by `||A||F ||B||F` is `3.204e-3` | Exploratory only; BF16 not approved |
| 794/1,025 panel cycles | Software scheduler model using the selected coefficients | Analytical estimate |
| 128 KiB SRAM sufficiency | Logical bytes plus a 25% planning margin | Capacity estimate; ports/macros unverified |
| Zero temporary external writes | Schedule property; only final C is written | Design invariant, not a hardware-counter measurement |
| GPU Grouped GEMM speedup | Not run; no CUDA/GPU result | Unavailable |
| Energy, power, p95, HBM counters | Not measured | Unavailable |
| RTL, FPGA timing/resource use, ASIC area | Not implemented/measured | Unavailable |

FP32 is the proposed initial numerical mode. BF16 remains unapproved because
the current probe is small and synthetic and does not establish model-quality,
gradient, or training stability.

## 3. Frozen algorithm and provenance

- Block operation: conventional `C = A B`, 4x4 block factorization.
- Rank: 49 products; no recursion or runtime selection.
- ID: `alphatensor_14236_rank49_candidate_4` (zero-based archive index 4).
- Source commit: `1949163da3bef7e3eb268a3ac015fd1c2dbfc767`.
- Source archive SHA-256:
  `15d27e300a68868710c2f5824f7987b10e004c6d7de6a3e65ae35caf42ed06a3`.
- Converted factorization JSON:
  `data/alphatensor_t4_rank49.json`; SHA-256
  `1efe2b8c4a1d039c893ac43ffc46c813ecc789c9986131856822f262a3bce1b1`.
- Selection metrics: U/V/W nonzeros `151/151/153`; max coefficient magnitude
  `2`; estimated transform and reconstruction work `204 + 138 = 342`
  add/sub-equivalent operations per scalar tile, under the estimator documented
  in `FACTORIZATION.md`.
- The conventional 4x4 block algorithm has rank 64. The product-count
  reduction is `1 - 49/64 = 23.4375%`; it does not imply the same speedup or an
  energy reduction.

The official source convention represents `(A B)^T`. The loader transposes
source U/V and maps source W output index `k*4+i` to conventional row-major
index `i*4+k`. Both conventions pass a full exact tensor check. The exact
source, license attribution, index derivation, and per-candidate scan are in
[FACTORIZATION.md](FACTORIZATION.md).

## 4. Architecture specification

The machine-readable spec is [architecture/architecture_spec.yaml](architecture/architecture_spec.yaml).

| Component | Proposed value |
|---|---|
| Cluster | One persistent MoE-T4-SC1 compute cluster |
| Matrix array | 16x16 outer product, 256 FP32 MAC lanes |
| Vector engine | Shared 256-lane FP32 transform/reconstruction |
| Tiles | Transformed `16x16x16`; original `64x64` output tile and `K=64` panel |
| Local storage | 128 KiB logical capacity target |
| DMA interface | 512-bit at 100 MHz, ideal 6.4 GB/s in this model |
| External memory | DDR4 example only; no board or effective rate selected |
| Initial precision | FP32 input, transforms, product, accumulation, output |
| Workload | Six forward/backward expert GEMM shapes from the project spec |

The 100 MHz clock is an engineering modeling target, not a timing-closed
frequency. The 512-bit bus assumes one full transfer each cycle; arbitration,
DRAM efficiency, refresh, and board-specific limitations are omitted.

### Compute accounting

For one K panel, the array performs `49 x 16 = 784` MAC cycles. The coefficient
pipeline model schedules 302 U/V transactions and 154 W transactions, with
vector work overlapped against the MAC array. It returns 794 cycles. The
same-array rank-64 baseline uses `64 x 16 + 1 = 1,025` cycles.

The model does not include physical routing, register-file ports, scheduler
stalls from actual RTL, clock timing, or board memory behavior. A comparison
against optimized Grouped GEMM must still be implemented and run on real
hardware.

## 5. SRAM and data movement

| Logical allocation | Bytes |
|---|---:|
| A/B ping-pong buffers | 65,536 |
| X/Y ping-pong buffers | 4,096 |
| P ping-pong buffers | 2,048 |
| C accumulator tile | 16,384 |
| Coefficient ROM and scheduler metadata | 3,376 |
| Raw payload | 91,440 |
| 25% margin | 22,860 |
| Payload with margin | 114,300 |
| 128 KiB target headroom | 16,772 |

The detailed schedule is in [architecture/memory_schedule.md](architecture/memory_schedule.md).
X/Y/P are local-only; final C tiles are the only matrix writes to external
memory. A/B reads are not eliminated.

For Gate+Up `M_e=512`, the analytical schedule reads 768 MiB of A/B panels and
writes 6 MiB of final output, or 774 MiB total. The ideal unique input/output
working set is about 62 MiB, so the current tile loop rereads inputs roughly
12.5x relative to that ideal. Reuse across neighboring output tiles is not
implemented in the schedule and is a key optimization risk.

## 6. Modeled workload and performance

The cycle script evaluates six GEMM shapes (forward and backward activation/
weight products) for expert token counts 128, 256, 512, 1,024, 2,048, and 4,096.
See `results/timing_model.csv`. The default uniform counts are synthetic; no
real routing/token histogram was supplied.

Representative Gate+Up forward case:

| Quantity | Rank 49 | Same-array rank-64 baseline |
|---|---:|---:|
| Shape | `512x4096 * 4096x3072` | same |
| Output tiles / K panels | 384 / 64 | 384 / 64 |
| Products | 1,204,224 | 1,572,864 |
| Cycles per K panel | 794 | 1,025 |
| Total modeled cycles | 19,808,256 | 25,485,312 |
| Latency at assumed 100 MHz | 0.1981 s | 0.2549 s |
| Modeled ratio | 1.286x | baseline |
| Temporary external bytes | 0 | not applicable |

This is a cycle-model result, not a GPU benchmark. It only compares the same
hypothetical array executing two block algorithms. It cannot establish the
project's GPU speedup target.

### Bandwidth sensitivity

One FP32 A/B panel pair is 32 KiB. At 100 MHz, the configured ideal DMA takes
512 cycles per pair (6.4 GB/s). The rank-49 compute panel takes 794 cycles, so
the modeled inter-panel stall is zero at that ideal rate. At an effective
bandwidth near 3.2 GB/s, the pair takes about 1,024 cycles and the modeled
rank-49 advantage over the rank-64 array falls to approximately 1.00x. To
retain at least 1.10x in the M=512 Gate+Up model, effective input bandwidth
needs to be about 3.52 GB/s or higher. These are model sensitivity estimates,
not board measurements.

## 7. Numerical validation

The exact tensor validator proves the algebraic identities over integers. CPU
functional tests execute finite-precision FP32 and compare to conventional
matrix multiplication; the 20-case result is reported above.

An exploratory 24-case BF16 emulation rounds inputs and transformed product
operands to BF16, with FP32 transforms/accumulation. Its maximum observed error
normalized by `||A||F ||B||F` was `3.204e-3`. No acceptance tolerance for model
quality or training has been established, so this is not evidence that BF16 is
acceptable. The first proposed datapath remains FP32 end-to-end.

## 8. Scope, risks, and closure gaps

**Included:** fixed factorization, exact tensor validation, CPU golden path,
single-cluster dataflow, logical storage budget, cycle model, six GEMM shapes.

**Not included:** routing, grouped expert dispatch, nonlinear SiLU/gating,
cross-expert gradient aggregation, full training, real token traces, CUDA,
optimized GPU baselines, RTL, FPGA board implementation, ASIC PHY, or energy
measurement.

Key risks:

1. **Memory locality and effective bandwidth:** current output-tile order
   repeatedly reloads A/B; real DMA efficiency is unknown.
2. **FP32 FPGA feasibility:** 256 FP32 MAC lanes plus 256 FP32 vector lanes may
   exceed a practical board's DSP, BRAM, or timing budget.
3. **SRAM banking/ports:** 128 KiB is a logical budget only; concurrent access
   demand has not been synthesized.
4. **Numerical behavior:** BF16 is not approved; full-model tolerances are
   unset.
5. **Cycle model fidelity:** no RTL, timing closure, memory controller, or
   p95/queueing model exists.
6. **Energy and economics:** no power model or prototype budget is available.

### Recommended engineering gates

1. Select an FPGA board and verify FP32 arithmetic, local-memory capacity, and
   DDR bandwidth against the proposed cluster before writing the full RTL.
2. Implement RTL and a cycle-accurate testbench; check exact factorization
   outputs against the CPU reference and assert zero external X/Y/P writes.
3. Measure board-level latency, power, bandwidth, and utilization for both the
   rank-49 kernel and a tuned baseline at identical shapes and token traces.
4. Only assess ASIC feasibility after FPGA results pass the project's latency
   and energy gates; then require a selected PDK, SRAM macros, synthesis, STA,
   DRC/LVS, and foundry/MPW quote.

There is no RTL implementation and no validated EDA installation in the
project. See [rtl/README.md](rtl/README.md) for implementation sequencing.

The older `scripts/simulate_architecture.py` Roofline output uses a separate
hypothetical 1.5 GHz / 800 GB/s scenario from `configs/default.yaml`; it is not
the SC1 cycle estimate and must not be combined with the 100 MHz SC1 results.

## 9. Owner inputs still needed

These are deliberately left open and do not block this analytical
specification:

1. Maximum budget for the first physical prototype.
2. Approval of an FPGA-first route or preference for an experimental ASIC.
3. Maximum acceptable electrical power.
4. FPGA board and host/DRAM platform.
5. Numerical acceptance thresholds for forward and backward workloads.
6. Real per-expert token-count traces and intended batch/sequence conditions.

## 10. References

- [AlphaTensor repository](https://github.com/google-deepmind/alphatensor), pinned
  to the commit recorded above; source archive and official notebook links are
  also recorded in `FACTORIZATION.md`.
- [Verilator documentation](https://verilator.org/guide/latest/).
- [Yosys documentation](https://yosyshq.readthedocs.io/projects/yosys/en/latest/).
- [OpenROAD Flow documentation](https://openroad-flow-scripts.readthedocs.io/en/latest/).
- [SkyWater SKY130 PDK documentation](https://skywater-pdk.readthedocs.io/en/main/);
  the PDK is an experimental/preview platform, not a guarantee of production
  readiness.
- [Caravel documentation](https://caravel-harness.readthedocs.io/en/latest/)
  for an open MPW harness example, not a selected fabrication route.
