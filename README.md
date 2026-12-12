# UPI complaint triage with LLMs

An AI system that sorts thousands of UPI app reviews by problem and by harm, tested against simple keyword rules, and used to decide what to fix first.

A self-initiated AI product case study by Shiv Tiwari. It uses public Play Store reviews only: no company data and no user interviews. Built with the help of an AI assistant.

## The question

Payment apps get thousands of reviews a week. Can AI sort them reliably, and does sorting by *harm* instead of *volume* change what a team should fix?

## What I did

1. **Collected reviews.** About 117,000 recent Play Store reviews from PhonePe, Google Pay, Paytm and BHIM, filtered to **8,656 real complaints** (5+ words, mostly 1–3 stars).
2. **Designed categories.** 10 complaint categories (transactions, login, app issues, cashback, fraud and others), plus a severity scale: did the user lose money, get blocked, or just get annoyed?
3. **Tested AI against simple rules.** On 150 labelled reviews:

   | | Keyword rules | AI (Gemini) |
   |---|---|---|
   | Overall accuracy | 70% | 93% |
   | Money-loss cases caught | 9 of 16 | **15 of 16** |

   Keywords can't read context. "Cashback nahi aaya" (cashback didn't come) and "paisa kat gaya" (money got deducted) look similar to a rule, but they mean very different things.
4. **Labelled 500 fresh reviews** with the AI and looked for patterns.
5. **Prioritised with RICE** and wrote a one-page PRD.

## Key findings

- **Cashback is the 2nd most common complaint, but nobody loses money.** Failed and stuck payments are less common, but involve real money. Counting complaints alone would set the wrong priorities.
- **Each app struggles differently:** BHIM with basics (slow app, sign-up), Paytm and Google Pay with offers, PhonePe with money and account issues.
- **Apps already show "pending", but users still don't understand it.** Often the money comes back on its own, but users aren't told clearly, so they panic, raise tickets, or pay twice.

## Recommendation

**Clear failed-payment status plus a duplicate-payment warning:**
- Tell users what happened, whether money was taken, and when it returns.
- If a payment is still pending and the user tries to pay the same person the same amount, warn them before they pay twice.

Clearer status ranked 1st on RICE (a small build that helps everyone with a failed payment). The duplicate warning comes directly from reviews of users paying twice. See [PRD.md](PRD.md).

**This feature needs no AI.** AI was the right tool for *finding* the problem in thousands of messy reviews, not for *solving* it.

## Limitations

- Reviews over-represent angry users. They show *what* breaks, not how often it happens to typical users.
- The 150-review test set was drafted with an AI and then checked by me, so the 93% is likely optimistic. The gap between AI and keywords is the more reliable result.
- The free AI tier limited me to a 500-review sample for the insights.
- Effort estimates in RICE are general assumptions, not engineering estimates.

## Files

| File | What's in it |
|---|---|
| [INSIGHTS.md](INSIGHTS.md) | Full findings |
| [RICE.md](RICE.md) | Prioritisation |
| [PRD.md](PRD.md) | The recommended feature |
| [complaint_taxonomy_v3.md](complaint_taxonomy_v3.md) | Categories and labelling rules |
| [DECISIONS.md](DECISIONS.md) | Every decision, why it was made, and its trade-off |
| `01`–`07` `.py` scripts | Data pull → filter → keyword baseline → AI classifier → evaluation → insights → RICE |
