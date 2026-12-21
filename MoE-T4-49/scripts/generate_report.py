import json
import sys
from datetime import datetime, timezone
from pathlib import Path

from _common import ROOT
from moe_t4.factorization import (
    FactorizationError,
    FactorizationUnavailable,
    validate_rank49,
)


def main():
    results = ROOT / "results"
    factor_path = results.parent / "data" / "alphatensor_t4_rank49.json"
    architecture_path = results / "architecture.json"
    benchmark_path = results / "benchmark.jsonl"
    benchmark_rows = []
    if benchmark_path.is_file():
        with benchmark_path.open("r", encoding="utf-8") as file:
            benchmark_rows = [json.loads(line) for line in file if line.strip()]

    architecture = None
    if architecture_path.is_file():
        architecture = json.loads(architecture_path.read_text(encoding="utf-8"))

    factorization_status = "Pending: factorization file not found"
    if factor_path.is_file():
        try:
            verified_factorization = validate_rank49(factor_path)
            factorization_status = (
                f"PASS: {verified_factorization.algorithm_id}; "
                "source and converted tensor identities exact"
            )
        except (FactorizationError, FactorizationUnavailable) as error:
            factorization_status = f"FAIL: {error}"

    lines = [
        "# MoE-T4-49 — informe de estado",
        "",
        f"Generado: {datetime.now(timezone.utc).isoformat()}",
        "",
        "> No confundir estimaciones analíticas con mediciones físicas. No hay",
        "> resultados GPU, ASIC ni de energía salvo que se midan explícitamente.",
        "",
        "| Categoría | Estado |",
        "|---|---|",
        f"| Identidad exacta y procedencia | {factorization_status} |",
        (
            f"| Benchmarks CPU | {len(benchmark_rows)} filas medidas |"
            if benchmark_rows
            else "| Benchmarks CPU | No disponibles |"
        ),
        (
            "| Estimación de arquitectura | Disponible (modelo idealizado) |"
            if architecture
            else "| Estimación de arquitectura | No generada |"
        ),
        "| GPU/CUDA y comparación con Transformer Engine | No medidos |",
        "| Energía/GEMM, energía/token y potencia | No medidas |",
        "",
    ]
    if benchmark_rows:
        lines.extend(
            [
                "## Mediciones CPU",
                "",
                "| Operación | M | K | N | BLAS (s) | MoE-T4 (s) | Error máx. | RSS (GiB) |",
                "|---|---:|---:|---:|---:|---:|---:|---:|",
            ]
        )
        for row in benchmark_rows:
            lines.append(
                f"| {row['operation']} | {row['m']} | {row['k']} | {row['n']} "
                f"| {row['reference_seconds']:.6g} | {row['bilinear_seconds']:.6g} "
                f"| {row['max_absolute_error']:.3e} "
                f"| {row['peak_rss_bytes'] / 2**30:.3f} |"
            )
    if architecture:
        lines.extend(
            [
                "",
                "## Estimación analítica (no medición)",
                "",
                f"- FLOP/s Roofline: `{architecture['roofline_flop_per_second']:.6g}`",
                f"- Tráfico temporal HBM supuesto: "
                f"`{architecture['temporary_hbm_bytes_by_design']}` bytes",
                f"- Tráfico SRAM (límite denso estimado): "
                f"`{architecture['sram_traffic_bytes_dense_upper_bound']}` bytes",
                f"- Ocupación teórica de arrays: "
                f"`{architecture['theoretical_array_occupancy']:.1%}`",
                f"- SRAM configurada: `{architecture['sram_bytes']}` bytes",
            ]
        )
    lines.extend(["", "No se determina GO/NO-GO sin benchmark comparable y mediciones.", ""])

    report_path = ROOT / "reports" / "latest.md"
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"Report: {report_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
