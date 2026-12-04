"""Reproduce the fixed research snapshot and assumption-only financial results."""
from pathlib import Path
import csv
import math

ROOT = Path(__file__).resolve().parents[1]
SCENARIOS = ("conservative", "base", "optimistic")
COST_KEYS = ("creative_design_cost", "technology_integration_cost", "event_operations_cost", "marketing_creator_cost", "fraud_security_cost", "legal_licensing_cost", "measurement_analytics_cost")

def read(relative):
    with (ROOT / relative).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def write(relative, rows):
    path = ROOT / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

def model(values):
    if any(not math.isfinite(v) or v < 0 for v in values.values()):
        raise ValueError("Model inputs must be finite and non-negative")
    target = values["target_contribution_margin"]
    if target >= 1:
        raise ValueError("Target margin must be below 100%")
    other = values["other_commercial_revenue"]
    direct = sum(values[k] for k in COST_KEYS)
    cost = direct * (1 + values["contingency_rate"])
    revenue = values["sponsor_package_revenue"] + other
    contribution = revenue - cost
    return dict(revenue=round(revenue, 2), direct_cost=round(direct, 2), total_cost=round(cost, 2), contribution=round(contribution, 2), margin=round(contribution / revenue, 8) if revenue else None, break_even_fee=round(max(0, cost - other), 2), target_margin_fee=round(max(0, cost / (1 - target) - other), 2))

def validate_data():
    sources = read("sources/source_register.csv")
    tournaments = read("data/processed/tournaments.csv")
    matches = read("data/processed/showmatches.csv")
    participants = read("data/processed/showmatch_participants.csv")
    sponsors = read("data/processed/sponsorship_evidence.csv")
    source_ids = {r["source_id"] for r in sources}
    tids = {r["tournament_id"] for r in tournaments}
    mids = {r["showmatch_id"] for r in matches}
    checks = {
        "unique_sources": len(source_ids) == len(sources),
        "unique_tournaments": len(tids) == len(tournaments),
        "unique_showmatches": len(mids) == len(matches),
        "source_references_resolve": all(set(r["source_ids"].split(";")) <= source_ids for r in tournaments + matches + participants + sponsors),
        "match_and_sponsor_tournament_links": all(r["tournament_id"] in tids for r in matches + sponsors),
        "participant_match_links": all(r["showmatch_id"] in mids for r in participants),
        "unique_participant_records": len({(r["showmatch_id"], r["team"], r["participant"]) for r in participants}) == len(participants),
        "unknown_audience_not_zero": all(r["showmatch_live_viewers"] == "" for r in matches),
        "valid_winner": all(r["winner"] == (r["team_a"] if int(r["score_a"]) > int(r["score_b"]) else r["team_b"]) and int(r["score_a"]) != int(r["score_b"]) for r in matches),
        "valid_audience_metrics": all(0 < int(r["average_viewers"]) <= int(r["peak_viewers"]) and int(r["hours_watched"]) > 0 for r in tournaments),
        "one_showmatch_per_sample_event": len(matches) == len(tournaments) and {r["tournament_id"] for r in matches} == tids,
        "roster_conflict_documented": any("KSCERATO" in r["notes"] and r["participant"] == "Liminha" for r in participants),
    }
    if not all(checks.values()):
        raise ValueError(f"Validation failures: {[k for k, v in checks.items() if not v]}")
    return checks

def main():
    checks = validate_data()
    assumptions = read("financial_model/scenario_assumptions.csv")
    results = []
    for scenario in SCENARIOS:
        values = {r["input"]: float(r[scenario]) for r in assumptions}
        result = model(values)
        results.append(dict(scenario=scenario, **result))
    write("financial_model/scenario_results.csv", results)
    base = results[1]
    other = float(next(r["base"] for r in assumptions if r["input"] == "other_commercial_revenue"))
    sensitivity = [dict(sponsor_fee=fee, cost_multiplier=mult, contribution=round(fee + other - base["total_cost"] * mult, 2)) for fee in range(20000, 100001, 10000) for mult in (.8, .9, 1, 1.1, 1.2)]
    write("financial_model/sensitivity_results.csv", sensitivity)
    write("documentation/data_validation_results.csv", [dict(check=k, result="PASS" if v else "FAIL") for k,v in checks.items()])
    for row in results:
        print(row)
    print(f"{len(checks)}/{len(checks)} data checks passed")
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("Optional chart skipped: install matplotlib")
        return
    data = read("data/processed/tournaments.csv")
    labels = [r["tournament"].replace(" Major", "") for r in data]
    fig, ax = plt.subplots(figsize=(9, 4.8))
    bars = ax.bar(labels, [int(r["peak_viewers"]) / 1e6 for r in data], color="#285575")
    ax.bar_label(bars, fmt="%.3f")
    ax.set_ylabel("Peak concurrent viewers (millions)")
    ax.set_title("CS2 Majors: full-tournament peak audience")
    ax.text(0, -.18, "Source snapshots: S03, S06, S17. Not showmatch-specific reach.", transform=ax.transAxes, fontsize=9)
    ax.set_ylim(0, 3.2)
    fig.tight_layout()
    fig.savefig(ROOT / "charts/tournament_peak_viewers.png", dpi=160)
    plt.close(fig)

if __name__ == "__main__":
    main()
