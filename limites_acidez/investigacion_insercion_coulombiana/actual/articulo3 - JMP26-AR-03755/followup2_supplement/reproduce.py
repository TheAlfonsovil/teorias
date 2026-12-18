"""Run the numerical pilots and optionally save their generated CSV outputs."""

import argparse
import csv
import io
import os
from pathlib import Path
import subprocess
import sys


PILOTS = {
    "pilot_short_range_fci": 18,
    "pilot_restoration_moments": 20,
    "pilot_restoration_refined": 8,
    "pilot_mobile_disperse": 200,
    "pilot_mobile_ims": 1820,
    "pilot_retained_excess": 504,
    "pilot_defect_hf": 24,
    "pilot_mobile_defect_hf": 27,
    "pilot_mobile_defect_hf_multiseed": 15,
}


def run_pilot(name, directory, env, output_dir):
    result = subprocess.run(
        [sys.executable, str(directory / f"{name}.py")],
        capture_output=True,
        check=True,
        env=env,
        text=True,
    )
    rows = list(csv.reader(io.StringIO(result.stdout)))
    expected_rows = PILOTS[name]
    if not rows or len(rows) - 1 != expected_rows:
        raise ValueError(
            f"{name}: expected {expected_rows} data rows, got {max(0, len(rows) - 1)}"
        )
    if output_dir is not None:
        (output_dir / f"{name}.csv").write_text(
            result.stdout, encoding="utf-8", newline=""
        )
    print(f"{name}: {expected_rows} output rows generated", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pilots", nargs="*", metavar="PILOT", help="script stems; defaults to all")
    parser.add_argument(
        "--output-dir",
        type=Path,
        help="directory in which to save generated CSV outputs",
    )
    args = parser.parse_args()
    if unknown := set(args.pilots) - PILOTS.keys():
        parser.error(f"unknown pilot(s): {', '.join(sorted(unknown))}")
    directory = Path(__file__).resolve().parent
    output_dir = args.output_dir.resolve() if args.output_dir else None
    if output_dir is not None:
        output_dir.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    env["OPENBLAS_NUM_THREADS"] = "1"
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    for name in args.pilots or PILOTS:
        run_pilot(name, directory, env, output_dir)


if __name__ == "__main__":
    main()
