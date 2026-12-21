# AlphaTensor factorization record

## Selected identity

- **Algorithm:** `alphatensor_14236_rank49_candidate_4` (zero-based archive index 4)
- **Rank/block:** 49 products of 4x4 blocks
- **Arithmetic:** standard integer arithmetic
- **Source:** [`alphatensor_14236_factorizations.npz`](https://github.com/google-deepmind/alphatensor/blob/1949163da3bef7e3eb268a3ac015fd1c2dbfc767/nonequivalence/alphatensor_14236_factorizations.npz)
- **Repository commit:** `1949163da3bef7e3eb268a3ac015fd1c2dbfc767`
- **Source archive SHA-256:** `15d27e300a68868710c2f5824f7987b10e004c6d7de6a3e65ae35caf42ed06a3`

The archive hash above is checked against the pinned file by the importer and
loader. The machine-readable matrices, including both source and converted
forms, are in [data/alphatensor_t4_rank49.json](data/alphatensor_t4_rank49.json).
The converted JSON SHA-256 is
`1efe2b8c4a1d039c893ac43ffc46c813ecc789c9986131856822f262a3bce1b1`.
The import command also writes a per-candidate
`results/alphatensor_candidate_metrics.csv` for the complete 14,236-row
comparison.

## Attribution and license

The AlphaTensor repository states that its software is Apache-2.0 and its other
materials are CC-BY-4.0. This factorization is from the published
`nonequivalence` data archive and is attributed to DeepMind:

> Copyright 2022 DeepMind Technologies Limited. AlphaTensor data, licensed
> under Creative Commons Attribution 4.0 International.

Paper: Fawzi et al., “Discovering faster matrix multiplication algorithms with
reinforcement learning,” *Nature* 610 (2022), DOI
[10.1038/s41586-022-05172-4](https://doi.org/10.1038/s41586-022-05172-4).

## Source convention and exact conversion

The official
[exploration notebook](https://github.com/google-deepmind/alphatensor/blob/1949163da3bef7e3eb268a3ac015fd1c2dbfc767/algorithms/explore_factorizations.ipynb)
defines its source tensor by

\[
T_{a,b,c}=1 \quad \text{when}\quad
a=4i+j,\; b=4j+k,\; c=4k+i,
\]

so the represented operation is \(A,B\mapsto(AB)^T\). The source archive
stores each factor with shape `[rank, 3, 16]`; the three factors therefore
become source matrices \(U_s,V_s,W_s\in\mathbb Z^{16\times49}\).

For the conventional output \(C=AB\), the loader applies

- \(U=U_s^T\), producing `[49,16]`;
- \(V=V_s^T\), producing `[49,16]`;
- `W[i*4+k, r] = Ws[k*4+i, r]`, producing `[16,49]`.

The output remapping follows directly from the source coordinate
`c = k*4+i`, while conventional row-major output uses `i*4+k`. It is not a
numerical approximation or a random-matrix check.

## Search and selection

The importer safely loads the official integer NPZ with `allow_pickle=False`
and scores all 14,236 rank-49 candidates. The complete per-candidate metrics
are written to the CSV above. It orders candidates by total
nonzero coefficients, estimated add/subtract count, reconstruction
add/subtract count, maximum coefficient magnitude, and finally archive index.

For candidate 4:

| Metric | Value |
|---|---:|
| Nonzeros in U / V / W | 151 / 151 / 153 |
| Total nonzeros | 455 |
| Maximum coefficient magnitude | 2 |
| Estimated transform add/subtracts | 204 |
| Estimated reconstruction add/subtracts | 138 |
| Estimated total add/subtracts | 342 |
| Approximate local working set | 93 KiB |
| SRAM target | 96 KiB |
| Temporary HBM matrix traffic by design | 0 bytes |

This is the sparsest candidate in the archive; candidate 0 has the same
nonzero count but 344 estimated add/subtracts. The operation estimate includes
binary addition chains for integer coefficients and combining terms, assumes
no common-subexpression reuse, and is not a timing result. The local working
set is schedule-dependent and is the same estimate for these candidates because
the 49 products are streamed one at a time.

Across the archive, total nonzeros range from 455 to 636, estimated
add/subtracts from 342 to 590, reconstruction add/subtracts from 138 to 218,
and maximum coefficient magnitude from 1 to 4. The per-candidate CSV records
the individual U/V/W counts, transform and reconstruction estimates, and the
same tile-based SRAM estimate for every rank-49 candidate.

## Exact validation

`moe_t4.exact_validator` independently checks every coefficient of each
16x16x16 tensor using Python integer arithmetic:

1. Source \(U_s,V_s,W_s\) against the official symmetrized tensor.
2. Converted \(U,V,W\) against the conventional \(AB\) tensor.

Both hashes are emitted by `python scripts/import_alphatensor_factorization.py`.

This establishes provenance and the mathematical identity only. It does not
establish that this candidate is faster or more energy-efficient on any GPU.
