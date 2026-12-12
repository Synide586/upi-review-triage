"""
Step 1: Pull recent Play Store reviews for 4 UPI apps.

Decisions (made by Shiv, see notes in chat):
- Apps: PhonePe, Google Pay, Paytm (market leaders) + BHIM (NPCI, smaller contrast app)
- Window: last 3 months (recent = still relevant; older reviews may describe fixed bugs)
- Language: English + Hinglish (Hindi written in English letters) kept whole.
  Reviews written in Devanagari (Hindi script) are dropped and counted, so the
  limitation is visible, not hidden.
- Privacy: reviewer names and profile pictures are NOT saved.
- Cap: at most MAX_PER_APP reviews per app. If an app hits the cap before
  reaching the 3-month cutoff, the output says so (we only got part of the window).
"""
import re
import time
from datetime import datetime, timedelta

import pandas as pd
from google_play_scraper import Sort, reviews

APPS = {
    "PhonePe": "com.phonepe.app",
    "Google Pay": "com.google.android.apps.nbu.paisa.user",
    "Paytm": "net.one97.paytm",
    "BHIM": "in.org.npci.upiapp",
}
WINDOW_DAYS = 90
# The big three get thousands of reviews a week, mostly "good app".
# A 5,000 cap covered only 5-16 days, so they get a higher cap.
# Decision: we want enough real complaints, not equal windows.
# Consequence: windows differ per app, so we never compare apps on counts.
MAX_PER_APP = {"PhonePe": 40000, "Google Pay": 40000, "Paytm": 40000, "BHIM": 40000}
BATCH = 200

DEVANAGARI = re.compile(r"[ऀ-ॿ]")
cutoff = datetime.now() - timedelta(days=WINDOW_DAYS)


def pull(app_name, app_id):
    rows, token = [], None
    while len(rows) < MAX_PER_APP[app_name]:
        batch, token = reviews(
            app_id, lang="en", country="in", sort=Sort.NEWEST,
            count=BATCH, continuation_token=token,
        )
        if not batch:
            break
        for r in batch:
            if r["at"] < cutoff:
                return rows, True  # reached the start of the window
            rows.append({
                "app": app_name,
                "review_id": r["reviewId"],
                "date": r["at"],
                "rating": r["score"],
                "text": r["content"],
                "thumbs_up": r["thumbsUpCount"],
                "app_version": r.get("reviewCreatedVersion"),
                "has_company_reply": r.get("replyContent") is not None,
            })
        if token is None:
            break
        time.sleep(0.5)  # be polite to the server
    return rows, False


all_rows, summary = [], []
for name, app_id in APPS.items():
    rows, full_window = pull(name, app_id)
    all_rows.extend(rows)
    dates = [r["date"] for r in rows]
    summary.append({
        "app": name,
        "pulled": len(rows),
        "oldest": min(dates).date() if dates else None,
        "newest": max(dates).date() if dates else None,
        "covers_full_3_months": full_window,
    })
    print(f"{name}: {len(rows)} reviews")

df = pd.DataFrame(all_rows)
df["text"] = df["text"].fillna("")
df["is_devanagari"] = df["text"].apply(lambda t: bool(DEVANAGARI.search(t)))
df["is_empty"] = df["text"].str.strip().eq("")

kept = df[~df["is_devanagari"] & ~df["is_empty"]].drop(columns=["is_devanagari", "is_empty"])
kept.to_csv("data/reviews_raw.csv", index=False, encoding="utf-8")

s = pd.DataFrame(summary)
s["devanagari_dropped"] = s["app"].map(df[df["is_devanagari"]].groupby("app").size()).fillna(0).astype(int)
s["empty_dropped"] = s["app"].map(df[df["is_empty"]].groupby("app").size()).fillna(0).astype(int)
s["kept"] = s["app"].map(kept.groupby("app").size()).fillna(0).astype(int)
s.to_csv("data/pull_summary.csv", index=False)
print()
print(s.to_string(index=False))
print("\nRating distribution of kept reviews (% per app):")
print((pd.crosstab(kept["app"], kept["rating"], normalize="index") * 100).round(1).to_string())
