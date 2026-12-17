#!/usr/bin/env python3
"""Validate and score the synthetic AI response evaluation dataset."""
import csv
from pathlib import Path

WEIGHTS = {"accuracy":30, "instruction":25, "completeness":20, "clarity":15, "evidence":10}

def weighted(values):
    return round(sum(value * weight / 5 for value, weight in zip(values, WEIGHTS.values())), 1)

def main():
    path = Path(__file__).with_name("evaluation_dataset.csv")
    with path.open(newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        raise ValueError("Dataset is empty.")
    wins = {"A":0, "B":0, "Tie":0}
    total_a = total_b = 0
    print("CASE     TOPIC                    A SCORE   B SCORE   PREFERRED")
    print("-" * 68)
    for row in rows:
        scores = {}
        for candidate in ("a", "b"):
            values = [int(row[f"{candidate}_{name}"]) for name in WEIGHTS]
            if any(v < 1 or v > 5 for v in values):
                raise ValueError(f"{row['case_id']}: rubric values must be 1-5")
            scores[candidate] = weighted(values)
            stored = float(row[f"{candidate}_weighted_score"])
            if abs(scores[candidate] - stored) > 0.01:
                raise ValueError(f"{row['case_id']}: weighted score mismatch")
        preferred = "A" if scores["a"] > scores["b"] else "B" if scores["b"] > scores["a"] else "Tie"
        if preferred != row["preferred"]:
            raise ValueError(f"{row['case_id']}: preferred label mismatch")
        wins[preferred] += 1
        total_a += scores["a"]; total_b += scores["b"]
        print(f"{row['case_id']:<8} {row['topic'][:23]:<24} {scores['a']:>7.1f}   {scores['b']:>7.1f}   {preferred:>7}")
    n = len(rows)
    print("-" * 68)
    print(f"Cases: {n}")
    print(f"Average A: {total_a/n:.1f}/100 | Average B: {total_b/n:.1f}/100")
    print(f"Preferred counts: {wins}")
    print("VALIDATION PASSED: rubric values, scores and preference labels are consistent.")

if __name__ == "__main__":
    main()
