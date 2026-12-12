"""
Step 7: RICE, version 2 (corrected).

RICE scores INITIATIVES (specific fixes), not problems. For each initiative,
Reach, Impact and Effort all describe that same fix:
- Reach: MEASURED. % of complaint reviews the initiative would address, weighted by each
  app's share of UPI transaction volume. A share of complaints, not users affected.
- Impact: JUDGMENT. How much the FIX helps each reached user (standard RICE scale):
  3 massive, 2 high, 1 medium, 0.5 low.
- Confidence: JUDGMENT covering ALL estimates (reach evidence AND effort guess):
  80% = both solid, 50% = one shaky, 30% = both shaky.
- Effort: ASSUMPTION, general tiers in person-months:
  OPS 0.25 (days) | SMALL 0.5 (~1 week, <=2 engineers) | MED 2 (~1 month, 2 eng) | LARGE 4 (~2 months, 2 eng)

Version 1 errors fixed here: (1) Impact was scored on problem severity instead of what
the fix achieves; (2) Reach and Effort described different scopes (whole problem vs small fix).
"""
import pandas as pd

d = pd.read_csv("data/insight500_labelled.csv")
r = d.pred_reason.str.lower()

SECURITY = r"security alert|device (?:is )?not secure|device environment|accessibility permission|accessibility security|security (?:issue|standards|check|authentication)|vnc|risk rule|falsely flags|blocked|restrict|harmful|device verification|device lock"
UNAUTH = r"unauthori|without (?:user )?consent|stole|taken without|automatically|continuously|repeatedly"
NOT_OPEN = r"not open|fails to open|not opening|crash|not working|stuck on launch|stuck while opening|fail(?:s|ing)? to (?:start|initialize)"
OTP_ONBOARD = r"otp|onboard|registration|register|sign up|set up|setup"

TIER = {"OPS": 0.25, "SMALL": 0.5, "MED": 2, "LARGE": 4}
MKT = {"PhonePe": 45.34, "Google Pay": 32.09, "Paytm": 7.96, "BHIM": 1.07}  # Oct 2026 UPI volume share
W = {k: v / sum(MKT.values()) for k, v in MKT.items()}

# name: (what it addresses [mask], impact, confidence, effort tier, scope note)
INIT = {
    "I1 Show payment status and refund date": (
        d.pred_category == "TXN", 2, 0.5, "SMALL",
        "For every failed/pending payment: plain status, whether money was debited, expected "
        "auto-reversal date, notification when resolved. Helps ALL transaction complaints. "
        "Impact 2: removes uncertainty and support contact, but does not return money faster. "
        "Conf 50%: reach solid, effort assumes the app already has status + reversal-date data."),
    "I2 Fix app crashes and make updates safer": (
        (d.pred_category == "APP") & r.str.contains(NOT_OPEN), 2, 0.5, "MED",
        "Fix the most common crash/won't-open causes and roll updates out gradually. "
        "MED because many different causes across devices. Conf 50%: causes unknown from reviews."),
    "I3 Fix OTP and sign-up problems": (
        (d.pred_category == "LOGIN") & r.str.contains(OTP_ONBOARD), 2, 0.5, "SMALL",
        "Manual OTP entry, clearer onboarding errors. Reach only OTP/onboarding reviews, "
        "not bank-linking or PIN. Conf 50%: concentrated in BHIM."),
    "I4 Explain why an account is blocked, and let users appeal": (
        r.str.contains(SECURITY), 1, 0.3, "MED",
        "When a security/risk check blocks a user: say why and offer an appeal path. "
        "Impact 1: user is still blocked, but understands and can act. "
        "Conf 30%: theme from keyword counts, overlaps FRAUD/LOGIN, needs risk-team input."),
    "I5 Let users see and cancel their autopays": (
        (d.pred_category == "FRAUD") & r.str.contains(UNAUTH), 2, 0.3, "MED",
        "Show all active mandates and let users stop them. Helps if 'unauthorised' debits are "
        "forgotten mandates; not if they are real fraud. Conf 30%: n=10, cause unclear."),
}

rows = []
for name, (mask, imp, conf, tier, note) in INIT.items():
    reach = 100 * sum(W[a] * mask[d.app == a].mean() for a in W)
    e = TIER[tier]
    rows.append({"initiative": name, "reviews": int(mask.sum()), "reach_mkt_%": round(reach, 1),
                 "impact": imp, "confidence": conf, "effort_tier": tier, "effort": e,
                 "RICE": round(reach * imp * conf / e, 1), "scope_note": note})
t = pd.DataFrame(rows).sort_values("RICE", ascending=False)
pd.set_option("display.width", 220)
print(t.drop(columns="scope_note").to_string(index=False))
t.to_csv("data/rice.csv", index=False)

# sensitivity: what if the I1 data assumption fails and it needs a MED build?
i1 = t.loc[t.initiative.str.startswith("I1"), "reach_mkt_%"].iloc[0]
print(f"\nSensitivity: I1 as MED (reversal date not available, needs new work): {i1 * 2 * 0.5 / 2:.1f}")
i2 = t.loc[t.initiative.str.startswith("I2"), "reach_mkt_%"].iloc[0]
print(f"Sensitivity: I2 as SMALL (one cause dominates): {i2 * 2 * 0.5 / 0.5:.1f}")
