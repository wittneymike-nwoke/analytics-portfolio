# Where Is Cash Getting Stuck?

**Finance analytics · Accounts receivable · AI-assisted independent practice project · December 2026**

![Accounts receivable aging dashboard](receivables-dashboard.svg)

## Business question

A company can report revenue and still struggle to collect cash. Which outstanding invoices deserve attention first, and how can a finance team translate an aging report into a targeted collections plan?

## Data and scope

A synthetic ledger of 96 invoices across 12 fictional customer accounts was generated for this demonstration. All amounts are in CAD; the snapshot is 30 November 2026. The data do not describe any real company, client or employer. The ledger includes invoice identifiers, customer identifiers, dates, invoice values and payments applied as of the snapshot.

## Analytical approach

1. Validate invoice IDs, date ordering and payment amounts.
2. Calculate outstanding balance as invoice amount less applied payments; classify invoices by days past due (current, 1–30, 31–60, 61–90 and 90+).
3. Reconcile the aging buckets to the ledger balance and the customer-level balances over 60 days past due to the aging total.
4. Rank customers by overdue balances older than 60 days and model an illustrative collection scenario.

## Findings

| Metric | Value |
| --- | ---: |
| Total invoiced | $1,086,800 |
| Payments applied | $353,125 |
| Outstanding receivables | $733,675 |
| Overdue receivables | $601,975 (82.0% of outstanding) |
| Over 60 days past due | $220,850 (30.1% of outstanding) |
| Top three customers' share of balances over 60 days | 48.1% |

1. C04: $41,300 over 60 days past due.
2. C02: $37,550 over 60 days past due.
3. C11: $27,350 over 60 days past due.

Aging reveals where collection effort can be focused. The largest three customer balances over 60 days represent 48.1% of that aging segment. Prioritizing these accounts provides a starting point, not a prediction of recoverability.

## Decision and recommended action

- Assign the oldest material invoices to collection owners; verify disputes, credits, payment promises and contact history before escalation.
- Review customers with high balances over 60 days first, while maintaining reminders on newer overdue invoices.
- Track collected cash, overdue balance and movement between aging bands weekly.

An illustrative scenario assumes recovery of 25% of balances over 60 days and 10% of balances 1–60 days overdue, generating **$93,325** in hypothetical cash collections. This is a sensitivity exercise, not a forecast or a write-off estimate.

## Visual design

The dashboard opens with three decision-relevant metrics. Horizontal bars compare balances on zero baselines, and muted teal and terracotta distinguish newer balances from older overdue amounts. The customer ranking connects the descriptive analysis to action. Direct labels show amounts; the footer explicitly identifies the data as synthetic.

## Limitations

The ledger is simulated and captures one snapshot only. It does not contain disputes, credit risk, payment history or historical snapshots. It cannot support DSO trends, probability-of-default estimates or causal conclusions. A real collection plan would require those data and appropriate approval.

## Reproduce the analysis

Download the CSV, results JSON and script into the same directory, then run `python analysis.py`. The standard-library Python script validates the ledger, calculates the figures and checks them against the published results. No third-party libraries are required.

- [Dashboard (SVG)](receivables-dashboard.svg)
- [Synthetic invoice dataset (CSV)](synthetic-invoices.csv)
- [Python analysis](analysis.py)
- [Calculated results (JSON)](results.json)

**Attribution:** AI-assisted practice case generated for portfolio development, using fictional data. Review, rerun and adapt the analysis before representing it as independent coursework; follow course rules on AI assistance.

[Back to portfolio](../../README.md)
