"""
Step 3: Keyword baseline. NO AI.

Why: before using an LLM, check how far simple rules get. If keywords are good
enough for a category, the LLM isn't needed there (cheaper, faster, explainable).

How: each category has a keyword list (English + common Hinglish). Categories are
checked in priority order (most severe first); the first match wins. No match → NONISSUE.
Severity: HIGH if money-loss words appear, NONE for NONISSUE, else MEDIUM for
blocking categories (TXN, LOGIN, APP) and LOW for the rest.

Honesty note: keywords were written from the taxonomy definitions and the 40
design reviews. The author (Claude) had also seen the test set while drafting
labels, so the baseline may be slightly optimistic.
"""
import re
import pandas as pd

RULES = [  # (category, regex) in priority order
    ("FRAUD", r"unauthori|without (my )?(consent|permission)|bina (meri )?marzi|marji|hack|account (was )?(blocked|block)|blocked my|data (is )?(not secure|leak)|fraudster|forced login"),
    ("TXN", r"debit|deduct|kat ga|kat gay|kaat|cut ho|paise cut|money cut|refund|not received|nahi mila|nahi aaya|pending|payment fail|transaction fail|not going|transfer (cannot|failed)|payment (is )?not|transaction (is )?not|failed"),
    ("LOGIN", r"\botp\b|log ?in|logging|regist|verif|\bsim\b|device lock|link (my )?bank|bank account.*link|upi pin|biometric|activate"),
    ("ADS", r"\bads?\b|advert|notification|pop ?ups?|reminder|spamming"),
    ("PRICE", r"charg|\bfees?\b|platform fee|convenience"),
    ("OFFER", r"cash ?back|case back|cash bk|offer|reward|coupon|scratch|refer|jackpot|voucher"),
    ("SUPPORT", r"customer (care|support|service)|support|ticket|helpline"),
    ("FEATURE", r"please add|add (an? )?option|should (be|have) (an? )?option|option (nahi|nahin)|wallet"),
    ("APP", r"not open|no open|not opening|not working|crash|slow|lag|hang|update|install|download|scan|qr|camera|error|glitch|bug|virus|location|freez|stuck|not respond|kam nahi"),
]
MONEY_LOSS = r"debit|deduct|kat ga|kat gay|kaat|paise cut|money cut|refund|not received|without (my )?(consent|permission)|unauthori"


def classify(text):
    t = str(text).lower()
    cat = next((c for c, rx in RULES if re.search(rx, t)), "NONISSUE")
    if cat == "NONISSUE":
        sev = "NONE"
    elif re.search(MONEY_LOSS, t):
        sev = "HIGH"
    elif cat in ("TXN", "LOGIN", "APP"):
        sev = "MEDIUM"
    else:
        sev = "LOW"
    return cat, sev


if __name__ == "__main__":
    df = pd.read_csv("data/test150_labels.csv")
    out = df[["n", "review_id", "app", "text"]].copy()
    out[["pred_category", "pred_severity"]] = df["text"].apply(lambda t: pd.Series(classify(t)))
    out.to_csv("data/pred_keyword.csv", index=False, encoding="utf-8")
    print("Saved data/pred_keyword.csv")
