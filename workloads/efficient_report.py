"""The same sales report after the three fixes. Same answer, less compute.

This file is the 'after' example used for the before and after measurement.
"""
import csv

from .data import build


def revenue_by_region(customers, orders):
    region_of = {c["id"]: c["region"] for c in customers}  # one pass, then instant lookups
    totals = {}
    for order in orders:
        region = region_of[order["customer_id"]]
        totals[region] = totals.get(region, 0) + order["amount"]
    return {k: round(v, 2) for k, v in sorted(totals.items())}


def order_count_by_region(db):
    rows = db.execute(  # one query instead of one per order
        "SELECT c.region, COUNT(*) FROM orders o JOIN customers c ON c.id = o.customer_id "
        "GROUP BY c.region ORDER BY c.region").fetchall()
    return dict(rows)


def energy_totals(path):
    kwh = cost = 0.0
    with open(path, newline="") as f:  # stream once, keep only the two columns needed
        reader = csv.reader(f)
        header = next(reader)
        i_kwh, i_cost = header.index("kwh"), header.index("cost")
        for row in reader:
            kwh += float(row[i_kwh])
            cost += float(row[i_cost])
    return round(kwh, 2), round(cost, 2)


def main():
    customers, orders, db, path = build()
    return {"revenue": revenue_by_region(customers, orders),
            "orders": order_count_by_region(db),
            "energy": energy_totals(path)}


if __name__ == "__main__":
    print(main())
