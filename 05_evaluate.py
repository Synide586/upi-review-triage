"""
Step 5: Score a classifier's predictions against the human-reviewed labels.

Usage: python 05_evaluate.py <predictions.csv> [answer_key.csv]
(answer key defaults to data/test150_labels.csv; severity is scored only if the key has it)

Reports, per category: n (true examples), precision, recall, F1.
- Precision: of reviews the classifier put in X, the share that really are X.
- Recall: of reviews that really are X, the share the classifier found.
Categories with n < 10 are marked: too few examples for a reliable score.
Also reports the metric that matters most for payments: recall on HIGH severity.
Overall accuracy is shown last, on purpose: it can hide failures on rare categories.
"""
import sys
import pandas as pd

pred_path = sys.argv[1]
gold_path = sys.argv[2] if len(sys.argv) > 2 else "data/test150_labels.csv"
gold = pd.read_csv(gold_path)
has_sev = "severity" in gold.columns
gold = gold[["n", "category", "text"] + (["severity"] if has_sev else [])]
pred = pd.read_csv(pred_path)[["n", "pred_category", "pred_severity"]]
d = gold.merge(pred, on="n")

rows = []
for c in sorted(d["category"].unique()):
    tp = ((d.category == c) & (d.pred_category == c)).sum()
    fp = ((d.category != c) & (d.pred_category == c)).sum()
    fn = ((d.category == c) & (d.pred_category != c)).sum()
    n = (d.category == c).sum()
    p = tp / (tp + fp) if tp + fp else 0.0
    r = tp / n if n else 0.0
    f = 2 * p * r / (p + r) if p + r else 0.0
    rows.append({"category": c, "n": n, "precision": round(p, 2), "recall": round(r, 2),
                 "F1": round(f, 2), "note": "n<10: unreliable" if n < 10 else ""})
rep = pd.DataFrame(rows).sort_values("n", ascending=False)
print(f"== {pred_path} ==\n")
print(rep.to_string(index=False))

if has_sev:
    high = d[d.severity == "HIGH"]
    caught = (high.pred_severity == "HIGH").sum()
    print(f"\nHIGH-severity recall (money lost / at risk): {caught}/{len(high)} = {caught/len(high):.2f}")
    pred_high = d[d.pred_severity == "HIGH"]
    if len(pred_high):
        ok = (pred_high.severity == "HIGH").sum()
        print(f"HIGH-severity precision: {ok}/{len(pred_high)} = {ok/len(pred_high):.2f}")
    print(f"Severity exact match: {(d.severity == d.pred_severity).mean():.2f}")
else:
    print("\n(no severity in this answer key; category only)")
print(f"\nOverall category accuracy: {(d.category == d.pred_category).mean():.2f}  (read last: hides rare-category failures)")

print("\nMost common confusions (true → predicted):")
wrong = d[d.category != d.pred_category]
print(wrong.groupby(["category", "pred_category"]).size().sort_values(ascending=False).head(8).to_string())

out = pred_path.replace(".csv", "_errors.csv")
wrong.to_csv(out, index=False, encoding="utf-8")
print(f"\nAll {len(wrong)} errors saved to {out}")
