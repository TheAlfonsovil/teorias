# Supplementary Material: Coulomb insertion at a prescribed electron chemical potential

**Alfonso Villar García**

This supplement contains the complete Python script, instructions for reproducing the illustrative charge-switching example in Section 4.2, and its expected output. The script regenerates the SVG source of Figure 1. It uses only the Python standard library. The example is illustrative; the script does not test the analytical results in the manuscript.

## S.1 Reproduction instructions

Use Python 3.8 or later. From the manuscript folder, run:

```text
python reproduce.py
```

The command prints the output in Sec. S.2 and writes `charge_switch.svg` in the same folder. Compare standard output with `reference_output.txt`. The script uses exact rational arithmetic to find the switches in the four-sector example; it is not a numerical verification of the analytical results.

## S.2 Reference output

The following is the complete standard output of the script.

```text
| Open interval for mu (Ha) | N_- | N_+ | S_res' |
| --- | ---: | ---: | ---: |
| (-inf, -1.50) | 0 | 0 | 0 |
| (-1.50, -1.00) | 0 | 1 | 1 |
| (-1.00, -0.70) | 1 | 1 | 0 |
| (-0.70, -0.25) | 1 | 2 | 1 |
| (-0.25, -0.20) | 2 | 2 | 0 |
| (-0.20, -0.10) | 2 | 3 | 1 |
| (-0.10, 0) | 3 | 3 | 0 |
S_res(-0.50) = 0.70 Ha
```

## S.3 Complete Python source

The Supplementary Material PDF reproduces the complete contents of the accompanying `reproduce.py` file.
