# Accounts Receivable Aging Analysis

Finance analytics practice project | November 2026 data snapshot

## About the project

An accounts receivable report helps a business understand how much money customers owe and which payments are overdue. This example uses a simulated ledger of 96 invoices across 12 fictional customer accounts to show how an aging analysis can support collection decisions.

![Outstanding receivables by aging period](receivables-dashboard.svg)

## Analysis

The Python script calculates unpaid balances by subtracting payments from invoice amounts. It then groups the remaining balances by days past due and checks that the aging report agrees with the total ledger balance. Customers are ranked by the amount they owe on invoices more than 60 days overdue.

| Summary | CAD |
| --- | ---: |
| Total invoices | $1,086,800 |
| Payments received | $353,125 |
| Outstanding balance | $733,675 |
| Overdue balance | $601,975 |
| More than 60 days overdue | $220,850 |

## Findings

About 82% of outstanding receivables are overdue. Customers C04, C02 and C11 account for 48.1% of balances more than 60 days past due. These accounts would be a reasonable starting point for follow-up, after checking for disputed invoices or agreed payment arrangements.

A simple scenario tests what would happen if 25% of balances more than 60 days overdue and 10% of balances 1–60 days overdue were collected. Under those assumptions, collections would amount to $93,325. This is an illustration rather than a forecast.

## Project files

- [Aging chart](receivables-dashboard.svg)
- [Sample invoice ledger (CSV)](synthetic-invoices.csv)
- [Python script](analysis.py)
- [Analysis results](results.json)

To reproduce the figures, save the CSV, JSON and Python script in the same folder and run `python analysis.py`. No additional Python packages are needed.

**Note:** This is an AI-assisted practice example with fictional data, not an analysis of a real business. It uses a single reporting date and does not include payment history or customer disputes.

[Back to portfolio](../../README.md)
