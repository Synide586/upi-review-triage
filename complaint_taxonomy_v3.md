# Complaint Taxonomy v3 (UPI apps: BHIM, Google Pay, Paytm, PhonePe)

> **FROZEN on 2026-12-13.** No more rule changes. v3 was revised after seeing the 150-review test set (poor fits 22 → 3), so its fit rate on that set is optimistic. Disclosed in the write-up.

Flat list of **10 categories**. Every review gets exactly ONE category.
Severity is a separate label (defined next). Category says *what* happened, severity says *how bad*.

---

## 1. Categories

| Code | Category | What belongs here | Owning team |
|---|---|---|---|
| TXN | **Transaction issues** | Payment failed or declined; money debited but not received; transfer completed very late; refund for a purchase or booking delayed | Payments / UPI ops |
| LOGIN | **Login & verification** | Can't sign in or register: OTP not arriving, SIM/device verification failing, UPI PIN setup, bank linking, re-login after phone change | Identity & Onboarding |
| APP | **Application issues** | Anything wrong with how the app works, looks or performs: won't install/open/update, crashes, slow, broken features (QR, camera, balance check, autopay toggle), UI problems, useful features removed in an update, permission/privacy prompts, phone flags the app as a virus, hard to use (incl. accessibility) | Mobile engineering / Design |
| ADS | **Ads & notifications** | Too many ads, pop-ups, promotional or reminder notifications. Working as designed, but users find it intrusive | Growth / Monetisation |
| OFFER | **Offers & cashback** | Cashback, scratch cards or offers not given, too small, unfair, or misleading | Marketing / Offers |
| PRICE | **Pricing** | Convenience, platform, recharge or other fees and surcharges | Pricing / Monetisation |
| FRAUD | **Fraud & account security** | Unauthorised transactions, account takeover, scam calls/messages, suspected data leak, account blocked or restricted by the app | Trust & Safety / Risk |
| SUPPORT | **Support** | Support itself is the main complaint: no human agent, bot loops, unanswered tickets | CX / Support ops |
| FEATURE | **Feature request** | User asks for something NEW that doesn't exist in the product yet (e.g. a savings pocket). Suggestions about existing areas go to that area's category (rule 12) | Product (roadmap) |
| NONISSUE | **Non-issue** | No identifiable problem: praise, jokes, gibberish, begging ("give ₹100 free"), vague negativity ("worst app") | None (excluded from dashboards) |

---

## 2. Labelling rules

1. **Label the main problem the user describes**, not a guessed root cause.
2. **If most of the complaint is about support failing, label SUPPORT**, even if a transaction problem started it (#25). Short mention of support alongside a main payment problem → TXN.
3. **Slowness alongside another issue → the other issue.** Slowness alone → APP.
4. **Android "accessibility permission" prompts are a security check.** If they block use → APP.
5. **Unauthorised money movement → FRAUD, not TXN.** TXN is for the user's own payments going wrong.
6. **Star rating never decides the category.**
7. **Language doesn't matter.** Label Hinglish by meaning.
8. **Category ≠ severity.** "Money debited, not received" and "payment failed" are both TXN; severity tells them apart.
9. **Every specific issue goes in the closest of the 9 issue categories.** NONISSUE is only for reviews with no identifiable problem. Specific but vague-sounding ("payment not going") is still an issue.
10. **Known awkward fits:** autopay / mandates that can't be turned off → APP. Bookings and bill-pay (metro, flights, recharges): payment or refund problem → TXN; app/feature problem → APP.
11. **Games of chance working as designed → NONISSUE** (e.g. "never win the jackpot", #26). Rewards promised and not paid, offers seen as weak or unfair (#17, #24) → OFFER, even though nothing is broken: it is a useful signal for the offers team.
12. **Label by topic, not by phrasing.** A suggestion goes in the category of what it is about: "increase cashback" → OFFER, "reduce fees" → PRICE, "add human support" → SUPPORT. FEATURE is only for something new.
13. **Loans, credit scores and investments are out of scope** (a separate product line). Label them by what went wrong: loan not credited → TXN; missing repayment option → FEATURE; credit score not updating → APP; loan rejected or market loss → NONISSUE.
14. **Ads or notifications as the main complaint → ADS.** Mentioned briefly next to another problem → the other problem.

---

## 2b. Severity (a second label on every review)

Category says *what* happened. Severity says *how bad* it is for the user.

| Level | Meaning | Example |
|---|---|---|
| **HIGH** | User lost money, or money or account is at risk | #27: ₹1,850 debited, not received |
| **MEDIUM** | User couldn't do what they came to do (pay, log in, use the app) | #21: can't log in |
| **LOW** | Annoying, but nothing blocked and no money lost | #31: ₹2 recharge fee |
| **NONE** | NONISSUE reviews only | #40: praise |

Severity rules:
- Judge severity from what the user says happened, not from how angry they sound.
- If unsure between two levels, choose the higher one only if money is mentioned; otherwise the lower one.

---

## 3. Known limitation: small taxonomy

Decision: keep the taxonomy small and force every issue into the closest category, rather than keeping an "Other" bucket.
- Reviews that fit poorly get a "closest" label, which may lower agreement between labellers (and between human and LLM) for those reviews.
- New problem types have no bucket to show up in; they will be hidden inside the closest category.
- Report this in the write-up's limitations section.
- **Measured with a `fit` column** on every labelled review: `good` = clearly belongs; `poor` = forced into the closest category. The share of `poor` makes this limitation a number instead of a guess.

---

## 4. Hypotheses to test on the full data (NOT findings)

From a 40-review sample, 10 per app (not proportional to real volume):
- Cashback complaints may be the largest group, possibly concentrated in BHIM and Paytm.
- A meaningful share of flagged 4-5 star reviews may be actionable (3 of 5 in the sample).
- Not-actionable reviews may be a large share (6 of 40).

---

## 5. Why these choices (Shiv to fill in, own words)

- Why 10 flat categories, no subcategories:
- Why no "Other" bucket for specific issues:
- Why Login is separate from App bugs:
- Why Pricing is separate from Offers:
- Why Fraud is its own category even though it is rare:
