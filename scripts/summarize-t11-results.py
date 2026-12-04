#!/usr/bin/env python3
"""Aggregate T11 BehaviorSpace CSVs into summary CSVs and optional Markdown tables."""
import argparse
from collections import Counter, defaultdict
import csv
import math
from pathlib import Path
import re
import statistics
import sys

SCENARIOS = ["Normal", "Peak", "Congestion", "Incidents"]
STRATEGIES = ["Nearest", "Least workload", "Multi-criteria"]
GOALS = [
    "Balanced",
    "Fast Delivery",
    "Minimize Late Orders",
    "Save Energy",
    "Load Balance",
    "Incident Resilience",
]
KPI_ORDER = ["Speed", "On-time", "Energy", "Balance", "Resilience"]

BENCHMARK_METRICS = [
    ("kpi-avg-completion-time", "speed", 2),
    ("kpi-ontime-rate", "ontime", 2),
    ("kpi-energy-per-order", "energy", 2),
    ("kpi-load-balance", "balance", 3),
    ("kpi-resilience", "resilience", 3),
    ("kpi-completed-orders", "completed", 2),
    ("kpi-pending-orders", "pending", 2),
    ("kpi-late-rate", "late", 2),
    ("kpi-total-energy", "total_energy", 1),
    ("kpi-avg-wait-time", "avg_wait", 2),
    ("kpi-total-charges", "charges", 2),
    ("kpi-congestion-events", "congestion", 1),
    ("kpi-recovery-rate", "recovery", 2),
]


def read_bs_table(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.reader(stream))
    for idx, row in enumerate(rows):
        if "[run number]" in row and "[step]" in row:
            header = row
            records = []
            for values in rows[idx + 1:]:
                if not values or not any(values):
                    continue
                if len(values) != len(header):
                    raise ValueError(f"Malformed CSV row in {path.name}: {values}")
                records.append(dict(zip(header, values)))
            return records
    raise ValueError(f"Missing BehaviorSpace header in {path}")


def clean_str(value):
    return value.strip().strip('"')


def to_float(value, field, row_info):
    num = float(value)
    if math.isnan(num) or math.isinf(num):
        raise ValueError(f"Invalid numeric value for {field} in {row_info}: {value}")
    return num


def stats(values):
    mean_v = statistics.mean(values)
    sd_v = statistics.stdev(values) if len(values) >= 2 else 0.0
    return mean_v, sd_v, min(values), max(values)


def summarize_benchmark(raw_path, out_path):
    records = read_bs_table(raw_path)
    if len(records) != 120:
        raise ValueError(f"Expected 120 rows in {raw_path.name}, got {len(records)}")

    grouped = defaultdict(list)
    for row in records:
        scen = clean_str(row["scenario-preset"])
        strat = clean_str(row["active-strategy"])
        seed = int(float(row["sim-seed"]))
        status = clean_str(row["model-status"])
        ticks = int(float(row["ticks"]))
        if status != "Done" or ticks < 300:
            raise ValueError(f"Incomplete run: {scen}/{strat}/seed={seed} ticks={ticks} status={status}")
        grouped[(scen, strat)].append((seed, row))

    summary_rows = []
    fieldnames = ["scenario", "strategy", "runs", "seeds"]
    for _, short, _ in BENCHMARK_METRICS:
        fieldnames.extend([f"{short}_mean", f"{short}_stdev", f"{short}_min", f"{short}_max"])

    for scen in SCENARIOS:
        for strat in STRATEGIES:
            items = grouped.get((scen, strat), [])
            seeds = sorted(seed for seed, _ in items)
            if seeds != list(range(1, 11)):
                raise ValueError(f"Expected seeds 1..10 for {scen}/{strat}, got {seeds}")
            entry = {
                "scenario": scen,
                "strategy": strat,
                "runs": len(items),
                "seeds": "1..10",
            }
            for col, short, dec in BENCHMARK_METRICS:
                vals = [to_float(r[col], col, f"{scen}/{strat}") for _, r in items]
                m, sd, lo, hi = stats(vals)
                entry[f"{short}_mean"] = f"{m:.{dec}f}"
                entry[f"{short}_stdev"] = f"{sd:.{dec}f}"
                entry[f"{short}_min"] = f"{lo:.{dec}f}"
                entry[f"{short}_max"] = f"{hi:.{dec}f}"
            summary_rows.append(entry)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        writer.writerows(summary_rows)
    return summary_rows


def extract_tradeoff_kpis(raw_text):
    return re.findall(r"\[\s*(Speed|On-time|Energy|Balance|Resilience)\b", raw_text)


def summarize_dss_matrix(raw_path, out_path):
    records = read_bs_table(raw_path)
    if len(records) != 240:
        raise ValueError(f"Expected 240 rows in {raw_path.name}, got {len(records)}")

    grouped = defaultdict(list)
    for row in records:
        scen = clean_str(row["scenario-preset"])
        goal = clean_str(row["management-goal"])
        seed = int(float(row["sim-seed"]))
        status = clean_str(row["model-status"])
        comparing = clean_str(row["is-comparing?"]).lower()
        winner = clean_str(row["recommended-strategy"])
        if status != "Done" or comparing != "false" or winner not in STRATEGIES:
            raise ValueError(f"Invalid DSS run: {scen}/{goal}/seed={seed} status={status} winner={winner}")
        grouped[(scen, goal)].append((seed, row))

    summary_rows = []
    fieldnames = [
        "scenario",
        "goal",
        "runs",
        "top_recommended",
        "nearest_wins",
        "least_workload_wins",
        "multi_criteria_wins",
        "rank1_score_mean",
        "rank1_score_stdev",
        "score_gap_mean",
        "near_tie_count",
        "top_drivers",
        "common_tradeoffs",
    ]

    for scen in SCENARIOS:
        for goal in GOALS:
            items = grouped.get((scen, goal), [])
            seeds = sorted(seed for seed, _ in items)
            if seeds != list(range(1, 11)):
                raise ValueError(f"Expected seeds 1..10 for {scen}/{goal}, got {seeds}")

            wins = Counter(clean_str(r["recommended-strategy"]) for _, r in items)
            max_wins = max(wins[s] for s in STRATEGIES)
            tied = [s for s in STRATEGIES if wins[s] == max_wins]
            top_rec = " / ".join(tied)
            scores = [to_float(r["item 1 decision-summary-data"], "rank1-score", f"{scen}/{goal}") for _, r in items]
            gaps = [to_float(r["item 4 decision-summary-data"], "score-gap", f"{scen}/{goal}") for _, r in items]
            near_ties = sum(1 for g in gaps if g < 0.05)

            drivers = Counter()
            tradeoffs = Counter()
            for _, r in items:
                drivers[clean_str(r["item 5 decision-summary-data"])] += 1
                drivers[clean_str(r["item 6 decision-summary-data"])] += 1
                for kpi in extract_tradeoff_kpis(r["item 8 decision-summary-data"]):
                    tradeoffs[kpi] += 1

            s_mean, s_sd, _, _ = stats(scores)
            g_mean, _, _, _ = stats(gaps)
            kpi_rank = lambda kv: (-kv[1], KPI_ORDER.index(kv[0]) if kv[0] in KPI_ORDER else 99, kv[0])
            top_drivers = ", ".join(f"{k} ({c})" for k, c in sorted(drivers.items(), key=kpi_rank)[:2])
            common_to = ", ".join(f"{k} ({c}/10)" for k, c in sorted(tradeoffs.items(), key=kpi_rank)[:2]) or "None"

            summary_rows.append({
                "scenario": scen,
                "goal": goal,
                "runs": len(items),
                "top_recommended": top_rec,
                "nearest_wins": wins["Nearest"],
                "least_workload_wins": wins["Least workload"],
                "multi_criteria_wins": wins["Multi-criteria"],
                "rank1_score_mean": f"{s_mean:.3f}",
                "rank1_score_stdev": f"{s_sd:.3f}",
                "score_gap_mean": f"{g_mean:.3f}",
                "near_tie_count": near_ties,
                "top_drivers": top_drivers,
                "common_tradeoffs": common_to,
            })

    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        writer.writerows(summary_rows)
    return summary_rows


def print_markdown(kpi_rows, dss_rows):
    print("### KPI Benchmark Summary (mean +/- stdev, 10 seeds)\n")
    print("| Scenario | Strategy | Speed (ticks) | On-time (%) | Energy (pin/don) | Balance (0..1) | Resilience (0..1) | Completed | Charges |")
    print("|---|---|---:|---:|---:|---:|---:|---:|---:|")
    for r in kpi_rows:
        print(
            f"| {r['scenario']} | {r['strategy']} | "
            f"{r['speed_mean']} +/- {r['speed_stdev']} | "
            f"{r['ontime_mean']} +/- {r['ontime_stdev']} | "
            f"{r['energy_mean']} +/- {r['energy_stdev']} | "
            f"{r['balance_mean']} +/- {r['balance_stdev']} | "
            f"{r['resilience_mean']} +/- {r['resilience_stdev']} | "
            f"{r['completed_mean']} | {r['charges_mean']} |"
        )

    print("\n### DSS Recommendation Matrix (10 seeds per scenario x goal)\n")
    print("| Scenario | Goal | Top Recommended | Nearest / Least / Multi (/10) | Rank1 Score | Avg Gap | Near-tie (<0.05) | Common Trade-offs |")
    print("|---|---|---|---:|---:|---:|---:|---|")
    for r in dss_rows:
        split = f"{r['nearest_wins']} / {r['least_workload_wins']} / {r['multi_criteria_wins']}"
        print(
            f"| {r['scenario']} | {r['goal']} | {r['top_recommended']} | {split} | "
            f"{r['rank1_score_mean']} +/- {r['rank1_score_stdev']} | {r['score_gap_mean']} | "
            f"{r['near_tie_count']}/10 | {r['common_tradeoffs']} |"
        )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results-dir", type=Path, default=Path(__file__).resolve().parents[1] / "experiments/results")
    parser.add_argument("--print-markdown", action="store_true")
    args = parser.parse_args()

    res_dir = args.results_dir.resolve()
    bench_in = res_dir / "t11-strategy-benchmark.csv"
    dss_in = res_dir / "t11-dss-goal-matrix.csv"
    kpi_out = res_dir / "t11-kpi-summary.csv"
    dss_out = res_dir / "t11-dss-matrix-summary.csv"

    kpi_rows = summarize_benchmark(bench_in, kpi_out)
    dss_rows = summarize_dss_matrix(dss_in, dss_out)

    print(f"Wrote {kpi_out} ({len(kpi_rows)} groups from 120 runs)")
    print(f"Wrote {dss_out} ({len(dss_rows)} cells from 240 comparison runs)")
    if args.print_markdown:
        print()
        print_markdown(kpi_rows, dss_rows)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as err:
        print(f"ERROR: {err}", file=sys.stderr)
        sys.exit(1)
