#!/usr/bin/env python3
"""Recompute paper Table 2 from saved predictions, without GPU dependencies."""
import argparse
import csv
import json
import math
from collections import defaultdict
from pathlib import Path
from statistics import mean, stdev

ROOT = Path(__file__).resolve().parents[1]
METHODS = ("baseline", "decision_adapter_layer25", "full_sequence_adapter_layer22", "ordinary_lora_layer22")
SEEDS = {20260903, 20260904, 20260905}
METRICS = ("ser", "aligned_ser", "conflict_acoustic_follow", "conflict_semantic_follow", "conflict_margin")


def recompute(root):
    groups = defaultdict(list)
    seen = set()
    for name, count in (("actor_cv6_baseline_predictions.jsonl", 1152),
                        ("actor_cv6_test_predictions.jsonl", 10368)):
        path = root / "results/raw_predictions" / name
        records = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
        if len(records) != count:
            raise ValueError(f"{name}: expected {count} predictions, found {len(records)}")
        for r in records:
            method, fold, seed = r["method"], int(r["fold"]), int(r["seed"])
            if method not in METHODS or fold not in range(1, 7):
                raise ValueError("Unexpected method/fold")
            if seed not in ({0} if method == "baseline" else SEEDS):
                raise ValueError("Unexpected seed")
            if int(r["actor"]) not in range(4 * (fold - 1) + 1, 4 * fold + 1):
                raise ValueError("Actor outside held-out fold")
            identity = (method, fold, seed, r["actor"], r["statement"], r["pair"], r["cell"])
            if identity in seen:
                raise ValueError(f"Duplicate prediction: {identity}")
            seen.add(identity)
            groups[method, fold, seed].append(r)

    folds = defaultdict(list)
    for method in METHODS:
        for fold in range(1, 7):
            seed_scores = []
            for seed in sorted({0} if method == "baseline" else SEEDS):
                rows = groups[method, fold, seed]
                conflict = [r for r in rows if r["conflict"]]
                aligned = [r for r in rows if not r["conflict"]]
                if (len(rows), len(conflict), len(aligned)) != (192, 96, 96):
                    raise ValueError(f"Unexpected cell counts: {method}, fold {fold}, seed {seed}")
                seed_scores.append({
                    "ser": mean(r["prediction"] == r["acoustic_label"] for r in rows),
                    "aligned_ser": mean(r["prediction"] == r["acoustic_label"] for r in aligned),
                    "conflict_acoustic_follow": mean(r["prediction"] == r["acoustic_label"] for r in conflict),
                    "conflict_semantic_follow": mean(r["prediction"] == r["discrete_label"] for r in conflict),
                    "conflict_margin": mean(r["acoustic_margin"] for r in conflict),
                })
            folds[method].append({key: mean(s[key] for s in seed_scores) for key in METRICS})

    results = []
    for method in METHODS:
        result = {"method": method, "n_folds": 6, "n_runs": 6 if method == "baseline" else 18}
        for metric in METRICS:
            values = [f[metric] for f in folds[method]]
            for suffix, value in (("mean", mean(values)), ("std", stdev(values)),
                                  ("min_fold", min(values)), ("max_fold", max(values))):
                result[f"{metric}_{suffix}"] = value
        results.append(result)
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT, help="Repository root")
    parser.add_argument("--check", action="store_true", help="Compare with archived aggregate")
    parser.add_argument("--output", type=Path, help="Optional CSV destination; fractions, not percentages")
    args = parser.parse_args()
    results = recompute(args.root)
    if args.check:
        with (args.root / "results/statistics/actor_cv6_aggregate.csv").open(newline="", encoding="utf-8") as handle:
            expected = {r["method"]: r for r in csv.DictReader(handle)}
        for result in results:
            for key, value in result.items():
                if key != "method" and not math.isclose(float(expected[result["method"]][key]), value, abs_tol=1e-9, rel_tol=1e-9):
                    raise ValueError(f"Aggregate mismatch: {result['method']} {key}")
        print("PASS: 11,520 predictions; fold/seed/sample checks; all recorded aggregate metrics match.")
    print("| Method | SER mean +/- SD | Aligned | Acoustic | Discrete-source | Fold range |")
    print("| --- | ---: | ---: | ---: | ---: | ---: |")
    for r in results:
        print(f"| {r['method']} | {100*r['ser_mean']:.1f} +/- {100*r['ser_std']:.1f} | "
              f"{100*r['aligned_ser_mean']:.1f} | {100*r['conflict_acoustic_follow_mean']:.1f} | "
              f"{100*r['conflict_semantic_follow_mean']:.1f} | "
              f"{100*r['ser_min_fold']:.1f}-{100*r['ser_max_fold']:.1f} |")
    if args.output:
        with args.output.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(results[0]))
            writer.writeheader()
            writer.writerows(results)


if __name__ == "__main__":
    main()
