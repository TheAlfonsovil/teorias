import argparse
import sys
from pathlib import Path

from _common import ROOT, load_config
from moe_t4.factorization import FactorizationError, FactorizationUnavailable, validate_rank49


def main():
    parser = argparse.ArgumentParser(description="Verify an exact 4x4 rank-49 identity")
    parser.add_argument("--factorization", type=Path)
    args = parser.parse_args()
    config = load_config(ROOT / "configs" / "default.yaml")
    path = args.factorization or ROOT / config["experiment"]["factorization"]
    try:
        factorization = validate_rank49(path)
    except (FactorizationError, FactorizationUnavailable) as error:
        print(f"BLOCKED: {error}", file=sys.stderr)
        return 2
    print("FACTORIZATION FOUND: TRUE")
    print("SOURCE PROVENANCE VERIFIED: TRUE")
    print("ORIGINAL TENSOR IDENTITY: PASS")
    print("CONVERTED TENSOR IDENTITY: PASS")
    print(f"RANK: {factorization.rank}")
    print(f"BLOCK SIZE: {factorization.block_size}")
    print(f"IDENTIFIER: {factorization.algorithm_id}")
    print(f"Source: {factorization.source}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
