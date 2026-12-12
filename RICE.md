# RICE prioritisation (version 2, corrected)

**RICE = Reach × Impact × Confidence ÷ Effort.** Higher scores go first.

**RICE scores initiatives, not problems.** Each row below is one specific fix, and its Reach, Impact and Effort all describe that same fix.

## Inputs

| Input | Where it comes from |
|---|---|
| **Reach** | **Measured:** % of complaint reviews this initiative would address, weighted by each app's share of UPI transaction volume (Oct 2026: PhonePe 45.3%, Google Pay 32.1%, Paytm 8.0%, BHIM 1.1%). A share of *complaints*, not a count of users affected |
| **Impact** | **Judgment** of how much *the fix* helps each reached user (standard RICE scale): 3 massive · 2 high · 1 medium · 0.5 low |
| **Confidence** | **Judgment** covering *all* estimates, both the reach evidence and the effort guess: 80% = both solid · 50% = one shaky · 30% = both shaky |
| **Effort** | **General assumption tiers**, in person-months: OPS 0.25 (days) · SMALL 0.5 (~1 week, ≤2 engineers) · MED 2 (~1 month, 2 engineers) · LARGE 4 (~2 months, 2 engineers) |

## Scores

| Initiative | What it does | Reviews | Reach | Impact | Conf. | Effort | **RICE** |
|---|---|---|---|---|---|---|---|
| **I1 Show payment status and refund date** | For every failed or pending payment: plain status, whether money was debited, expected auto-reversal date, a notification when resolved | 41 | 9.8% | 2 | 50% | SMALL | **19.7** |
| I2 Fix app crashes and make updates safer | Fix the most common crash / won't-open causes; roll out updates gradually | 45 | 9.4% | 2 | 50% | MED | **4.7** |
| I3 Fix OTP and sign-up problems | Manual OTP entry, clearer onboarding errors | 25 | 2.2% | 2 | 50% | SMALL | **4.5** |
| I4 Explain why an account is blocked, and let users appeal | Tell blocked users why, and offer a self-serve appeal path | 29 | 7.0% | 1 | 30% | MED | **1.1** |
| I5 Let users see and cancel their autopays | Show all active mandates with one-tap revoke | 10 | 2.7% | 2 | 30% | MED | **0.8** |

**Why each score:**
- **I1:** reaches *all* transaction complaints, not only money-loss ones, because everyone with a failed or pending payment benefits from knowing its status. Impact 2, not 3: it removes uncertainty and the need to contact support, but doesn't return money faster. Confidence 50%: reach is solid (TXN F1 0.94), but SMALL effort assumes the app already has the status and expected reversal date.
- **I2:** MED, because "won't open / crashes" covers many different causes across many devices; one week of fixes wouldn't cover them all. Confidence 50%: the causes can't be seen from reviews.
- **I3:** small to build but small reach. It only covers OTP and onboarding reviews (not bank linking or PIN), and most come from BHIM, which handles ~1% of UPI volume.
- **I4:** Impact 1, because the user is still blocked but now understands why and can act. Confidence 30%: the theme comes from keyword counts, overlaps FRAUD and LOGIN reviews, and needs risk-team data.
- **I5:** helps only if "unauthorised" debits are actually forgotten mandates, not real fraud. Confidence 30%: n=10, cause unclear.

## Sensitivity

| Scenario | RICE |
|---|---|
| I1 if the expected reversal date isn't available and needs new work (MED) | 4.9, roughly tied with I2 and I3 |
| I2 if one crash cause dominates and a week fixes it (SMALL) | 18.8, close to I1 |

**I1 leads only if its SMALL-effort assumption holds.** The first thing to confirm with engineering: *do we already know, for each failed or pending payment, whether money was debited and when it will be reversed?*

**Note:** not every problem needs engineering. Cheap fixes such as a help article on refund timelines, a ready support reply, or releasing updates to a few users first can go out immediately. RICE here ranks the product changes.

## Recommendation

1. **Write the PRD for I1, Show payment status and refund date**, with confirming the data assumption as the first open question. If that data isn't available, I1, I2 and I3 are effectively tied, and the choice comes down to harm and regulation (where I1 still wins: money is involved, and the RBI sets reversal turnaround times; verify before citing).
2. **I2 (fix app crashes)** goes to engineering as quality work. Ask them to check whether one crash cause dominates; if it does, it's a quick win.
3. **I3 (fix OTP and sign-up)** is a quick win for BHIM specifically.
4. **I4 and I5**: discovery with the risk and Trust & Safety teams before building anything.

## What changed from version 1 (and why)

| Error in v1 | Fix in v2 |
|---|---|
| Impact scored the *problem's* severity (money loss = 3) instead of what the *fix* achieves | Impact now describes the fix: showing the payment status informs, it doesn't refund, so 2 |
| Reach and Effort described different scopes: Reach for *all* crashes, Effort for *one week* of fixes | Each initiative has one scope; crashes became MED |
| Payment-status reach counted only money-loss reviews | Counts all transaction complaints, since everyone with a failed payment benefits |
| Login fix reach counted all 53 login reviews | Counts only OTP/onboarding reviews (25) |
| Confidence only covered reach evidence | Covers effort uncertainty too |

---
Market share sources (Oct 2026, as reported citing NPCI): [UPI Payment Apps Comparison 2026](https://factsandguides.com/upi-payment-apps-comparison/), [UPI Transactions (SMC)](https://www.smcinsurance.com/finance/articles/upi-transactions). Verify against NPCI's monthly app-wise statistics before citing.
