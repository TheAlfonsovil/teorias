# Reproducing the spin calculations

The Supplementary Material PDF contains the complete script, instructions, and expected output. To reproduce the results from the source folder, use Python 3.8 or later and run:

```text
python reproduce.py
```

Compare stdout with `reference_output.txt`. The output lists the six-particle traces and characteristic polynomial, then the twelve-particle factors with coefficients in descending powers of \(t\), and the weighted multiplicity check. Factors for sectors containing no spin three are \(1\) and are omitted from stdout. The script also verifies the Young dimension identities and the block-deletion probabilities from the manuscript.

The script uses only the Python standard library and requires no external data or network access. Do not use Python's `-O` option, which disables the verification assertions. The ZIP archive is retained as a local backup and is not part of the submission.
