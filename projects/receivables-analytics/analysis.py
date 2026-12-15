"""Reproduce the receivables analysis from the synthetic invoice ledger.
Run: python analysis.py (Python 3.9+, standard library only).
"""
from pathlib import Path
from datetime import date
import csv
import json
from collections import defaultdict
from decimal import Decimal

ROOT = Path(__file__).resolve().parent
AS_OF = date(2026, 11, 30)
LABELS = ["Current", "1–30 days", "31–60 days", "61–90 days", "90+ days"]

with (ROOT / "synthetic-invoices.csv").open(newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
assert len({r["invoice_id"] for r in rows}) == len(rows), "Duplicate invoice IDs"

aging = dict.fromkeys(LABELS, Decimal(0))
old_by_customer = defaultdict(Decimal)
billed = paid = Decimal(0)
for row in rows:
    invoice_date = date.fromisoformat(row["invoice_date"])
    due_date = date.fromisoformat(row["due_date"])
    amount = Decimal(row["invoice_amount_cad"])
    applied = Decimal(row["payments_applied_cad"])
    assert invoice_date <= AS_OF and invoice_date <= due_date
    assert 0 <= applied <= amount
    days = (AS_OF - due_date).days
    balance = amount - applied
    bucket = 0 if days <= 0 else 1 if days <= 30 else 2 if days <= 60 else 3 if days <= 90 else 4
    aging[LABELS[bucket]] += balance
    if days > 60:
        old_by_customer[row["customer_id"]] += balance
    billed += amount
    paid += applied

outstanding = sum(aging.values())
overdue = outstanding - aging["Current"]
old = aging["61–90 days"] + aging["90+ days"]
assert outstanding == billed - paid, "Ledger reconciliation failed"
assert sum(old_by_customer.values()) == old, "Customer reconciliation failed"
ranking = dict(sorted(old_by_customer.items(), key=lambda item: (-item[1], item[0])))
top_three = sum(list(ranking.values())[:3])
scenario = Decimal("0.25") * old + Decimal("0.10") * (overdue - old)

def number(value):
    return float(value)

result = {
    "as_of": AS_OF.isoformat(), "currency": "CAD",
    "invoices": len(rows), "customers": len({r["customer_id"] for r in rows}),
    "billed": number(billed), "paid": number(paid), "open": number(outstanding),
    "overdue": number(overdue), "overdue_share": number(overdue / outstanding),
    "over_60": number(old), "over_60_share": number(old / outstanding),
    "aging": {k: number(v) for k, v in aging.items()},
    "over_60_by_customer": {k: number(v) for k, v in ranking.items()},
    "top_3_share_of_over_60": number(top_three / old),
    "scenario_cash": number(scenario),
}
expected = json.loads((ROOT / "results.json").read_text(encoding="utf-8"))
assert result == expected, "Results differ from published figures"
print(json.dumps(result, indent=2, ensure_ascii=False))
print("All reconciliation checks passed.")
