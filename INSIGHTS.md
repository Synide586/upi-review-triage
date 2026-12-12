# Insights: what UPI app users complain about

**Data:** 500 complaint reviews (125 per app: BHIM, Google Pay, Paytm, PhonePe), Sep 13 - Dec 11, 2026 (Google Pay: Nov 18 - Dec 11 only). Labelled by Gemini (gemini-3.6-flash, prompt v2).

**Read these numbers with care:**
- Labels come from the AI classifier: 0.93 accuracy and 15/16 money-loss recall on a 150-review test set, but that test set was AI-drafted and human-reviewed, so the real accuracy is likely lower.
- 125 reviews per app means each per-app percentage has a margin of roughly ±8 points. Treat small differences as noise.
- Equal samples per app: pooled numbers are an average of the four apps, not weighted by real user numbers.
- Public reviews skew towards angry users. This shows what goes wrong and where, not how often it happens to the average user.

---

## 1. Complaint volume and harm rank problems differently

| Category | Reviews (of 500) | Money lost / at risk (HIGH) | Rank by count | Rank by severity |
|---|---|---|---|---|
| Application issues (APP) | 143 | 1 | 1 | 1 |
| Transaction issues (TXN) | 41 | **24** | 4 | **2** |
| Fraud & account security (FRAUD) | 20 | **16** | 7 | **3** |
| Login & verification (LOGIN) | 53 | 0 | 3 | 4 |
| Support | 31 | 6 | 5 | 5 |
| Offers & cashback (OFFER) | 99 | 0 | **2** | **6** |

Severity weights: HIGH = 10, MEDIUM = 3, LOW = 1 (a judgment call: losing money is about 10 times worse than an annoyance).

**Finding:** Cashback is the second most common complaint but causes no money loss, so it drops to 6th on severity. Fraud is 7th by count but 3rd on severity. **A team that works from complaint counts would put cashback ahead of fraud and failed transactions.**

**Robustness:**
- **Stable:** APP and TXN are in the top 2 in every view: full sample, the shared Nov 18 - Dec 11 window, and milder weights (5/2/1).
- **Less stable:** FRAUD and LOGIN move in and out of the top 4 depending on weights and time window.
- **Weak check:** the shared window has 205 reviews, 125 of them Google Pay, so it mostly reflects Google Pay.

## 2. Each app has a different problem profile

Share of each app's reviews (%):

| | BHIM | Google Pay | Paytm | PhonePe |
|---|---|---|---|---|
| APP | **35** | 30 | 22 | 26 |
| LOGIN | **23** | 3 | 8 | 8 |
| OFFER | 19 | 24 | **30** | 6 |
| TXN | 7 | 10 | 5 | 10 |
| FRAUD | 1 | 3 | 3 | **9** |
| SUPPORT | 2 | 2 | 9 | **12** |
| PRICE | 2 | 3 | 1 | **11** |
| Money lost / at risk (HIGH) | 6 | 7 | 9 | **16** |

- **BHIM:** basics break. Slow app, won't open, and onboarding/OTP failures (about a quarter of reviews).
- **Paytm and Google Pay:** cashback and offer disappointment is the biggest share. That's loud but low harm.
- **PhonePe:** the highest share of money-at-risk reviews (16%), plus fees, support and fraud/account blocks.

## 3. Cross-cutting themes (from the AI's one-line reasons; rough keyword counts)

| Theme | Approx. reviews | Notes |
|---|---|---|
| **Money debited, not credited / refund pending** | ~30 HIGH | Failed recharges, UPI Lite top-ups, bookings; refunds that take days |
| **Security and risk checks blocking legitimate users** | ~29 | Spread across APP, LOGIN and FRAUD: "device not secure", accessibility-permission blocks, accounts blocked without reason, risk flags. All 4 apps |
| **App won't open, crashes, breaks after an update** | ~47 | Mostly APP; often after updates |
| **Slow / laggy** | ~48 | Over half from BHIM |
| **Balance / history shown wrong** | ~34 | Mostly Google Pay and PhonePe |
| **OTP / onboarding failure** | ~23 | Mostly BHIM: "unable to onboard", can't type OTP manually, wrong "mobile data" check |
| **UPI Lite problems** | ~8 | Small but half are money-at-risk |

The security-checks theme doesn't appear in any single category; it only shows up when reading across them. It's a classic trade-off: **stricter fraud controls lock out more genuine users.** Too loose, and FRAUD complaints rise; too strict, and users can't open the app or are blocked without explanation.

## 4. Shortlist for prioritisation (RICE)

1. Money debited but not credited / slow refunds (TXN, HIGH)
2. Security and risk checks blocking legitimate users (cross-cutting)
3. Unauthorised debits and unexplained account blocks (FRAUD, HIGH)
4. App won't open / crashes after updates (APP, MEDIUM)
5. Onboarding / OTP failures (LOGIN, mainly BHIM)

**Deliberately not shortlisted:** cashback and offers. High volume, no money loss, and largely a business choice rather than a defect.
