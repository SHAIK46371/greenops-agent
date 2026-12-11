"""A sales report written the wasteful way. It gives the right answer, slowly.

This file is the 'before' example. The agent should flag three problems in it.
"""
import csv

from .data import build


def revenue_by_region(customers, orders):
    totals = {}
    for order in orders:
        # Waste 1: scans the whole customer list for every single order.
        for customer in customers:
            if customer["id"] == order["customer_id"]:
                region = customer["region"]
                totals[region] = totals.get(region, 0) + order["amount"]
                break
    return {k: round(v, 2) for k, v in sorted(totals.items())}


def order_count_by_region(db):
    counts = {}
    order_rows = db.execute("SELECT customer_id FROM orders").fetchall()
    for (customer_id,) in order_rows:
        # Waste 2: one database query per order.
        region = db.execute("SELECT region FROM customers WHERE id = ?", (customer_id,)).fetchone()[0]
        counts[region] = counts.get(region, 0) + 1
    return dict(sorted(counts.items()))


def energy_totals(path):
    # Waste 3: loads every row and every column into memory, then loops twice.
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    kwh = sum(float(r["kwh"]) for r in rows)
    cost = sum(float(r["cost"]) for r in rows)
    return round(kwh, 2), round(cost, 2)


def main():
    customers, orders, db, path = build()
    return {"revenue": revenue_by_region(customers, orders),
            "orders": order_count_by_region(db),
            "energy": energy_totals(path)}
    


if __name__ == "__main__":
    print(main())
