"""
Step 6: Insights from the 500 Gemini-labelled reviews (125 per app).

1. Per-app shares: % of each app's complaints in each category.
   (Percentages, never raw counts: apps had different time windows.)
2. Severity-weighted ranking: each review scores HIGH=10, MEDIUM=3, LOW=1, NONE=0.
   The weights are a PM judgment ("losing money is ~10x worse than an annoyance"),
   not a measured fact. Ranking is also checked with milder weights (5/2/1).
3. Robustness: repeat the ranking using only reviews from the shared window
   (Nov 18 - Dec 11, when all 4 apps have data).

Pooled numbers average the four apps equally (125 each), so they are NOT
weighted by each app's real user base.
"""
import pandas as pd

s = pd.read_csv("data/insight500.csv", parse_dates=["date"])
p = pd.read_csv("data/pred_insight500.csv")
d = s.merge(p, on="n")
d.to_csv("data/insight500_labelled.csv", index=False, encoding="utf-8")


def ranking(df, w):
    df = df.assign(score=df.pred_severity.map(w))
    issues = df[df.pred_category != "NONISSUE"]
    out = pd.DataFrame({
        "reviews": issues.groupby("pred_category").size(),
        "HIGH": issues[issues.pred_severity == "HIGH"].groupby("pred_category").size(),
        "weighted_score": issues.groupby("pred_category").score.sum(),
    }).fillna(0).astype(int)
    out["share_of_weighted_%"] = (100 * out.weighted_score / out.weighted_score.sum()).round(1)
    out["rank_by_count"] = out.reviews.rank(ascending=False, method="min").astype(int)
    out["rank_by_severity"] = out.weighted_score.rank(ascending=False, method="min").astype(int)
    return out.sort_values("weighted_score", ascending=False)


W = {"HIGH": 10, "MEDIUM": 3, "LOW": 1, "NONE": 0}
W_MILD = {"HIGH": 5, "MEDIUM": 2, "LOW": 1, "NONE": 0}

print("=== 1. Share of each app's reviews by category (%) ===")
print((pd.crosstab(d.pred_category, d.app, normalize="columns") * 100).round(0).astype(int).to_string())
print("\nHIGH-severity (money lost / at risk) share of each app's reviews (%):")
print((d.groupby("app").pred_severity.apply(lambda x: (x == "HIGH").mean()) * 100).round(0).to_string())

print("\n=== 2. Ranking, all 500 (weights 10/3/1) ===")
r = ranking(d, W)
print(r.to_string())
print("\nTop 4 with milder weights (5/2/1):", list(ranking(d, W_MILD).index[:4]))

print("\n=== 3. Robustness: shared window Nov 18 - Dec 11 only ===")
win = d[d.date >= "2026-11-18"]
print("reviews in window per app:", win.app.value_counts().to_dict())
rw = ranking(win, W)
print(rw[["reviews", "HIGH", "weighted_score", "rank_by_severity"]].to_string())
print("\nTop 4 full sample :", list(r.index[:4]))
print("Top 4 shared window:", list(rw.index[:4]))
