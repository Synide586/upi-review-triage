# PRD: Clear failed-payment status and a duplicate-payment warning

*Self-initiated case study. Evidence comes from public app reviews, not company data.*

## Problem

UPI apps already show a status such as "pending" when a payment gets stuck. Reviews show it isn't enough. Users still don't know whether their money was taken or when it will come back, so they panic, call it fraud, raise tickets, or **pay a second time**.

**Evidence:** in 500 reviews across PhonePe, Google Pay, Paytm and BHIM, 41 were about failed or stuck payments, and 24 involved money taken but not received. Across the reviews we read, users wrote things like "money deducted but transaction failed", "pending for 48 hours with no update" and "recharge debited, not credited, had to do it twice".

Often the money comes back on its own within days. **The user just isn't told clearly, and some pay twice in the meantime.**

**What apps show today:** *(to fill in from a real screenshot of a failed or pending payment)*

## Who it's for

Anyone whose UPI payment failed or is pending.

## Solution

**Part 1: Clear status.** On the payment screen, and in a notification, show one of these states:

| State | What the user sees |
|---|---|
| Pending | "Your bank is still confirming. Don't pay again." |
| Failed, no money taken | "Payment failed. No money was debited." |
| Failed, money taken | "₹X was debited. It will be returned by [date]." |
| Refunded | "₹X has been returned to your account." (sent as a notification) |

**Part 2: Duplicate-payment warning (new).** If a payment is still pending and the user starts paying **the same person the same amount**, show:

> "Your ₹500 payment to Ramesh is still being confirmed. Paying again may charge you twice. **Wait** or **Pay anyway**?"

The user can still pay. The warning only makes sure it's a deliberate choice.

**Not in this version:** speeding up the refunds themselves, and refunds for bookings or purchases.

## Success metrics

| Metric | Goal |
|---|---|
| **Support tickets per 1,000 failed payments** (main metric) | Down |
| Repeat payments to the same person and amount while the first is pending | Down |
| Refunds that arrive by the date shown | Stays high (we must not show wrong dates) |
| Users who tap "Pay anyway" and the first payment then succeeds | Watch: shows whether the warning stops real double charges or just adds friction |

There's no baseline yet; these would be measured before launch.

## Biggest open question

Does the app already know, for each failed payment, whether money was debited and when it will be returned? If yes, Part 1 is about a one-week build. Part 2 only needs to know a payment is pending, which the app already shows, so it's small either way.

## Note

This feature needs **no AI**. It's plain status logic. AI was useful earlier, to find this problem in thousands of reviews, but not to solve it.
