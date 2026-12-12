"""
Step 2: Keep only substantive complaints. Simple rules, no AI.

Rules (decided in chat):
- Substantive = 5 or more words. Short reviews ("good app", "worst") have no
  information about WHAT went wrong, so they can't help find problems.
- Complaint = rating 1, 2 or 3. 3-star is kept because it's often
  "works, but <problem>".
- Remove duplicate review IDs and copy-pasted identical text.

Known blind spot, measured not hidden: some 4-5 star reviews also describe a
problem ("good app but refund not received"). We count roughly how many using
a crude keyword check. The check is only an estimate of the blind spot's size,
not a classifier.
"""
import pandas as pd

MIN_WORDS = 5
PROBLEM_WORDS = r"refund|not received|deducted|debited|failed|fail|pending|stuck|otp|blocked|fraud|scam|kyc|cashback|error|problem|issue|nahi|nhi"

df = pd.read_csv("data/reviews_raw.csv", parse_dates=["date"])
df = df.drop_duplicates("review_id")
df["words"] = df["text"].str.split().str.len()

substantive = df[df["words"] >= MIN_WORDS]
low_star = substantive[substantive["rating"] <= 3].assign(source="low_star")

# Decision (Shiv): 4-5 star reviews that mention a problem word are kept,
# tagged, and the classifier decides whether they are real problems.
# Reason: we saw serious ones ("paisa cut gaya") rated 5 stars.
high_star_long = substantive[substantive["rating"] >= 4]
missed_est = high_star_long[high_star_long["text"].str.lower().str.contains(PROBLEM_WORDS, regex=True)]
flagged = missed_est.assign(source="high_star_flagged")

complaints = pd.concat([low_star, flagged]).drop_duplicates(subset=["app", "text"])
complaints.to_csv("data/complaints.csv", index=False, encoding="utf-8")

summary = pd.DataFrame({
    "pulled": df.groupby("app").size(),
    "window_from": df.groupby("app")["date"].min().dt.date,
    "window_to": df.groupby("app")["date"].max().dt.date,
    "5+_words": substantive.groupby("app").size(),
    "low_star_kept": complaints[complaints.source == "low_star"].groupby("app").size(),
    "high_star_flagged_kept": complaints[complaints.source == "high_star_flagged"].groupby("app").size(),
    "total_kept": complaints.groupby("app").size(),
}).fillna(0)
print(summary.to_string())
print(f"\nTotal complaints kept: {len(complaints)}")
print("\nRating split of all kept reviews (% per app):")
print((pd.crosstab(complaints["app"], complaints["rating"], normalize="index") * 100).round(1).to_string())
