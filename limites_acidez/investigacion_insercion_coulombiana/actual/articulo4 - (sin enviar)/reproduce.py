"""Reproduce the ensemble and tail diagnostics for both clamped grids."""

import csv
from math import exp, fsum, isfinite, log
from pathlib import Path
from statistics import median

K_B_HARTREE = 3.166811563e-6
INPUT = (
    Path(__file__).resolve().parents[1]
    / "articulo3" / "followup2_supplement" / "pilot_defect_hf.csv"
)
REFINED = Path(__file__).with_name("refined_scan.csv")
HELIUM = Path(__file__).with_name("helium_audit.csv")
SIZES = {2, 4, 6, 8, 10, 12}
LEGACY_SPACINGS = {1.4, 2.0, 3.0, 4.0}
NEW_SPACINGS = {3.5, 4.0, 4.5, 5.0}
QUANTILES = (0.05, 0.50, 0.90, 0.95, 0.99)
SENSITIVITY_TEMPERATURES = (
    500, 1000, 3000, 5000, 7500, 10000, 15000, 20000, 30000,
    50000, 75000, 100000, 250000, 500000, 1000000,
)
SIZE_PRIORS = {"inverse_size": -1, "equal_sizes": 0, "size": 1}


def load_scan(path, expected_spacings):
    groups = {}
    with path.open(newline="", encoding="utf-8") as source:
        for row in csv.DictReader(source):
            size = int(row["M"])
            spacing, pure, doped, defect = (
                float(row[key])
                for key in ("spacing", "pure_hf", "doped_hf", "defect_b_counterpoise")
            )
            if not all(map(isfinite, (spacing, pure, doped, defect))):
                raise ValueError(f"Nonfinite scan value for M={size}, spacing={spacing}")
            group = groups.setdefault(size, {})
            if spacing in group:
                raise ValueError(f"Duplicate geometry for M={size}, spacing={spacing}")
            group[spacing] = pure, doped, defect
    if set(groups) != SIZES or any(
        set(group) != expected_spacings for group in groups.values()
    ):
        raise ValueError(f"Unexpected size/spacing grid in {path}")
    return groups


def base_weights(group, spacing_weight):
    spacings = sorted(group)
    return {
        d: (spacings[min(i + 1, len(spacings) - 1)] - spacings[max(i - 1, 0)]) / 2
        if spacing_weight else 1.0
        for i, d in enumerate(spacings)
    }


def conditional_weights(group, temperature, *, spacing_weight, product):
    reference = int(product)
    minimum = min(row[reference] for row in group.values())
    weights = base_weights(group, spacing_weight)
    if temperature is not None:
        for d in weights:
            weights[d] *= exp(-(group[d][reference] - minimum) / (K_B_HARTREE * temperature))
    normalization = fsum(weights.values())
    return {d: weight / normalization for d, weight in weights.items()}


def weighted_defects(groups, temperature, *, spacing_weight=False, product=False):
    for group in groups.values():
        weights = conditional_weights(
            group, temperature, spacing_weight=spacing_weight, product=product,
        )
        yield from ((group[d][2], weight / len(groups)) for d, weight in weights.items())


def thermal_enclosure(group, spreads, temperature, *, product, spacing_weight=True):
    reference = int(product)
    minimum = min(row[reference] for row in group.values())
    scale = K_B_HARTREE * temperature
    forced_low, other_high, possible_high, other_low = [], [], [], []
    for d, base in base_weights(group, spacing_weight).items():
        pure, doped, defect = group[d]
        pure_spread, doped_spread, he_spread = spreads.get(d, (0.0, 0.0, 0.0))
        gap = (doped if product else pure) - minimum
        high = base * exp(-gap / scale)
        low = base * exp(-(gap + (doped_spread if product else pure_spread)) / scale)
        if defect - doped_spread > 0:
            forced_low.append(low)
        else:
            other_high.append(high)
        if defect + pure_spread + he_spread > 0:
            possible_high.append(high)
        else:
            other_low.append(low)
    lower = fsum(forced_low) / fsum(forced_low + other_high)
    upper = fsum(possible_high) / fsum(possible_high + other_low)
    return lower, upper


def report_sensitivity(groups, spreads):
    print("\ntemperature,size_prior,spacing_measure,pure_mass,pure_lower,pure_upper,"
          "doped_mass,doped_lower,doped_upper")
    for temperature in SENSITIVITY_TEMPERATURES:
        for spacing_name, spacing_weight in (("quadrature", True), ("equal_points", False)):
            for prior_name, power in SIZE_PRIORS.items():
                normalizer = fsum(m**power for m in groups)
                values = []
                for product in (False, True):
                    per_size = []
                    for m, group in groups.items():
                        weights = conditional_weights(
                            group, temperature, spacing_weight=spacing_weight, product=product,
                        )
                        mass = fsum(w for d, w in weights.items() if group[d][2] > 0)
                        lower, upper = thermal_enclosure(
                            group, spreads[m], temperature, product=product,
                            spacing_weight=spacing_weight,
                        )
                        per_size.append(tuple(v * m**power for v in (mass, lower, upper)))
                    values.extend(fsum(column) / normalizer for column in zip(*per_size))
                print(f"{temperature},{prior_name},{spacing_name},"
                      + ",".join(f"{value:.6e}" for value in values))

    print("\nlimit,size_prior,spacing_measure,pure_mass,doped_mass")
    for limit in ("zero_plus", "infinity"):
        for spacing_name, spacing_weight in (("quadrature", True), ("equal_points", False)):
            for prior_name, power in SIZE_PRIORS.items():
                size_weights = {m: m**power for m in groups}
                normalizer = fsum(size_weights.values())
                masses = []
                for product in (False, True):
                    reference = int(product)
                    weighted_mass = 0.0
                    for m, group in groups.items():
                        base = base_weights(group, spacing_weight)
                        if limit == "zero_plus":
                            minimum = min(row[reference] for row in group.values())
                            retained = {
                                d: weight for d, weight in base.items()
                                if group[d][reference] == minimum
                            }
                        else:
                            retained = base
                        conditional_mass = fsum(
                            weight for d, weight in retained.items()
                            if group[d][2] > 0
                        ) / fsum(retained.values())
                        weighted_mass += conditional_mass * size_weights[m]
                    masses.append(weighted_mass / normalizer)
                print(f"{limit},{prior_name},{spacing_name},"
                      + ",".join(f"{value:.6e}" for value in masses))


def summarize(weighted):
    ordered = sorted(weighted)
    # Use a prefix sum to keep exact grid cutoffs stable under floating-point addition.
    cdf = [
        fsum(weight for _, weight in ordered[:i])
        for i in range(1, len(ordered) + 1)
    ]
    quantiles = [
        next(value for (value, _), mass in zip(ordered, cdf) if mass >= p)
        for p in QUANTILES
    ]
    q95 = quantiles[3]
    fraction_positive = fsum(weight for value, weight in ordered if value > 0)
    excess = fsum(weight * max(value - q95, 0) for value, weight in ordered)
    return (*quantiles, q95 + excess / 0.05, fraction_positive)


def main():
    legacy = load_scan(INPUT, LEGACY_SPACINGS)
    updated = load_scan(REFINED, NEW_SPACINGS)
    refined = {size: legacy[size] | updated[size] for size in sorted(SIZES)}
    rescored = {
        size: {d: refined[size][d] for d in sorted(LEGACY_SPACINGS)}
        for size in sorted(SIZES)
    }
    print("ensemble,p05,p50,p90,p95,p99,ES95,Pr(b>0)")
    for label, groups, temperature, spacing_weight, product in (
        ("legacy uniform", legacy, None, False, False),
        ("legacy precursor 10000 K", legacy, 10000, False, False),
        ("legacy precursor 3000 K", legacy, 3000, False, False),
        ("rescored legacy uniform", rescored, None, False, False),
        ("refined uniform points", refined, None, False, False),
        ("refined uniform spacing", refined, None, True, False),
        ("refined precursor 10000 K", refined, 10000, True, False),
        ("refined precursor 3000 K", refined, 3000, True, False),
        ("refined product 10000 K", refined, 10000, True, True),
    ):
        statistics = summarize(weighted_defects(
            groups, temperature, spacing_weight=spacing_weight, product=product,
        ))
        energies = ",".join(f"{value:.6f}" for value in statistics[:-1])
        print(f"{label},{energies},{statistics[-1]:.6e}")

    print("\nspacing,median,min,max")
    for spacing in sorted(LEGACY_SPACINGS | NEW_SPACINGS):
        values = sorted(group[spacing][2] for group in refined.values())
        print(f"{spacing},{values[2]:.6f},{values[0]:.6f},{values[-1]:.6f}")

    print("\nM,d4_change_pure,d4_change_doped,d4_change_defect")
    for size in sorted(SIZES):
        changes = [
            new - old for new, old in zip(refined[size][4.0], legacy[size][4.0])
        ]
        print(f"{size}," + ",".join(f"{change:.6f}" for change in changes))

    print("\nM,spacing,defect,pure_gap,doped_gap")
    for size, group in refined.items():
        pure_min = min(pure for pure, _, _ in group.values())
        doped_min = min(doped for _, doped, _ in group.values())
        for spacing, (pure, doped, defect) in sorted(group.items()):
            if defect > 0:
                print(f"{size},{spacing},{defect:.6f},{pure - pure_min:.6f},"
                      f"{doped - doped_min:.6f}")

    print("\nM,spacing,lowest_sampled_difference,seed_interval_low,seed_interval_high")
    spreads = {size: {} for size in SIZES}
    with REFINED.open(newline="", encoding="utf-8") as source:
        for row in csv.DictReader(source):
            size, spacing = int(row["M"]), float(row["spacing"])
            defect = float(row["defect_b_counterpoise"])
            pure, doped, helium = (
                float(row[f"{fragment}_seed_spread"])
                for fragment in ("pure", "doped", "helium")
            )
            spreads[size][spacing] = pure, doped, helium
            print(f"{size},{spacing:g},{defect:.6f},"
                  f"{defect - doped:.6f},{defect + pure + helium:.6f}")

    print("\nspacing,pure_spread_median,doped_spread_median,helium_spread_median")
    for d in sorted(NEW_SPACINGS):
        values = [median(spreads[m][d][i] for m in SIZES) for i in range(3)]
        print(f"{d:g}," + ",".join(f"{value:.6f}" for value in values))

    print("\nM,P_pure,P_doped,median_pure,median_doped,Q95_pure,Q95_doped,"
          "ES95_pure,ES95_doped,Neff_pure,Neff_doped,overlap,KL_doped_vs_pure")
    for size, group in refined.items():
        pure, doped = (
            conditional_weights(group, 10000, spacing_weight=True, product=product)
            for product in (False, True)
        )
        summaries = [summarize((group[d][2], w) for d, w in law.items())
                     for law in (pure, doped)]
        short = [summary[i] for i in (1, 3, 5) for summary in summaries]
        effective = [1 / fsum(w*w for w in law.values()) for law in (pure, doped)]
        overlap = fsum(min(pure[d], doped[d]) for d in group)
        kl = fsum(doped[d] * (log(doped[d]) - log(pure[d])) for d in group)
        print(f"{size},{summaries[0][-1]:.6e},{summaries[1][-1]:.6e},"
              + ",".join(f"{value:.6f}" for value in (*short, *effective, overlap, kl)))

    print("\nreference,temperature,branch_probability_lower,branch_probability_upper")
    for product, temperature in ((False, 10000), (False, 3000), (True, 10000)):
        intervals = [
            thermal_enclosure(group, spreads[size], temperature, product=product)
            for size, group in refined.items()
        ]
        print(f"{'doped' if product else 'pure'},{temperature},"
              + ",".join(f"{fsum(bounds)/len(intervals):.6e}" for bounds in zip(*intervals)))

    with HELIUM.open(newline="", encoding="utf-8") as source:
        audit = {
            (int(row["M"]), float(row["spacing"])): (
                float(row["helium_fci"]) - float(row["helium_min"]),
                float(row["helium_seed_spread"]),
            )
            for row in csv.DictReader(source)
        }
    if set(audit) != {(m, d) for m in SIZES for d in NEW_SPACINGS}:
        raise ValueError("Unexpected helium audit grid")
    corrections = [correction for correction, _ in audit.values()]
    print("\nhelium_fci_correction_min,helium_fci_correction_max")
    print(f"{min(corrections):.9f},{max(corrections):.9f}")
    print("M,spacing,uhf_defect,helium_only_fci_defect")
    for (m, d), (correction, spread) in sorted(audit.items()):
        if spread != spreads[m][d][2]:
            raise ValueError(f"Helium seed spread differs between datasets at M={m}, d={d}")
        defect = refined[m][d][2]
        if defect > 0 >= defect + correction:
            print(f"{m},{d:g},{defect:.9f},{defect + correction:.9f}")

    report_sensitivity(refined, spreads)


if __name__ == "__main__":
    main()
