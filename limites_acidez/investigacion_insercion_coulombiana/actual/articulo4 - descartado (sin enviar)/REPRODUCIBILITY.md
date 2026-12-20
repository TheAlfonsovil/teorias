# Reproducibility archive

The [Auxiliary Supplementary Material](./supplementary_material_auxiliary.pdf) includes the complete scripts, CSV data, and expected results, including the Article 3 integral/UHF implementation needed by the proton benchmark scripts. It has no embedded archive. The ZIP is an optional local convenience copy, not a submission file.

## Requirements

Verified with Python 3.14.0, NumPy 2.4.1, and SciPy 1.17.1.

## Reproduce the reported outputs

Run from the common parent of `articulo3` and `articulo4`. If starting with only the PDFs, first save each listing as the indicated relative path.

```powershell
python -B .\articulo4\reproduce.py
python -B .\articulo4\proton_benchmark\reproduce.py
python -B .\articulo4\proton_benchmark\polarized_scan.py
```

The proton benchmark commands print results matching `scan.csv` and `polarized_scan.csv` in their respective directories. The first command recomputes the helium-chain summary tables from the supplied original scan, refined scan, and helium audit data. Its final tables report the nominal favorable masses and both sampled-branch enclosure endpoints for all 90 finite-temperature, size-prior, and spacing-measure combinations, plus exact \(T\to0^+\) and \(T\to\infty\) limits for the six weighting schemes.

To rerun the electronic scans that generate the refined helium data:

```powershell
python -u .\articulo4\refine_scan.py | Set-Content -Encoding ascii .\articulo4\refined_scan.csv
python -B .\articulo4\audit_helium.py | Set-Content -Encoding ascii .\articulo4\helium_audit.csv
```

These are finite-grid calculations using sampled UHF solutions, not certified global minima. The scripts reproduce the numerical illustrations; they do not verify the analytical estimates or imply continuous-geometry, bulk, or rate predictions.
