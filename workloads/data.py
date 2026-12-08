"""Builds the same sample data every time, so runs can be compared fairly."""
import csv
import os
import random
import sqlite3
import tempfile


def build(n_customers=1500, n_orders=6000, seed=7):
    rng = random.Random(seed)
    customers = [{"id": i, "region": rng.choice(["North", "South", "East", "West"])}
                 for i in range(n_customers)]
    orders = [{"id": i, "customer_id": rng.randrange(n_customers),
               "amount": round(rng.uniform(5, 500), 2)} for i in range(n_orders)]

    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE customers (id INTEGER PRIMARY KEY, region TEXT)")
    db.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER, amount REAL)")
    db.executemany("INSERT INTO customers VALUES (?, ?)", [(c["id"], c["region"]) for c in customers])
    db.executemany("INSERT INTO orders VALUES (?, ?, ?)",
                   [(o["id"], o["customer_id"], o["amount"]) for o in orders])

    path = os.path.join(tempfile.gettempdir(), "greenops_sensor_log.csv")
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ts", "site"] + [f"c{i}" for i in range(16)] + ["kwh", "cost"])
        for i in range(60000):
            w.writerow([i, i % 9] + [rng.random() for _ in range(16)]
                       + [round(rng.uniform(0, 3), 3), round(rng.uniform(0, 1), 3)])
    return customers, orders, db, path
