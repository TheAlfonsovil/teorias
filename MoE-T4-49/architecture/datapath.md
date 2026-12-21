# Datapath and cycle model

## Frozen algorithm and numerical mode

- One fixed AlphaTensor 4x4 standard-arithmetic factorization, rank 49.
- Factorization ID: `alphatensor_14236_rank49_candidate_4`.
- No recursion or run-time algorithm selection.
- FP32 input, transforms, products, accumulation, and output for the initial
  hardware model. BF16 is exploratory and is not approved.
- Exact integer tensor identities for both source and converted conventions
  pass; floating-point execution is not bitwise identical to a conventional
  GEMM because its operation order differs.

## Tile dimensions and work

One transformed product tile has `TM=TN=TK=16`. Each tile maps to a 64x64
region of the original matrices, with a 64-element K panel. For every
transformed K panel:

1. Transform A and B blocks into X and Y in ascending rank order.
2. Execute 49 products, each a 16x16 outer product accumulated across 16 K
   steps.
3. Immediately route each P tile through its W coefficients into the 16
   output-block accumulators.
4. Retain the C accumulator across all K panels; write it after the final
   panel.

The selected factorization has 302 nonzero U/V coefficients and 153 nonzero W
coefficients. The single W coefficient `+2` uses two vector-add transactions,
so the cycle model schedules 154 W transactions per K panel. The resulting
vector schedule has 456 coefficient transactions. These are scheduled vector
transactions, not a count of scalar FLOPs.

| Work per K panel | Rank 49 | Conventional block baseline |
|---|---:|---:|
| 4x4 block products | 49 | 64 |
| Array MAC cycles | 784 | 1,024 |
| Transform/reconstruction work | Shared vector engine, overlapped | None |
| Modeled panel cycles | 794 | 1,025 |

The standard baseline is the same 16x16 FP32 array executing ordinary 4x4
block multiplication. It is **not** cuBLAS, CUTLASS, Transformer Engine, or a
measured GPU Grouped GEMM.

## Pipeline assumptions

- One MAC array executes a single rank product at a time.
- The vector engine is shared by U/V transforms and W reconstruction.
- Two X/Y operand slots and two P slots permit overlap.
- Rank order is fixed from 0 through 48.
- One MAC lane performs one FP32 multiply-accumulate per cycle.
- A coefficient `+2` is modeled as two vector add transactions.
- DMA can overlap computation after the initial panel load if the assumed
  bandwidth is sustained.
- Control, arbitration, accumulator hazards, clock-domain crossings, refresh,
  ECC, and DRAM turnaround penalties are not modeled.

The 794/1,025 cycle counts come from a software scheduler model, not an RTL
simulation or a measured clock count.
