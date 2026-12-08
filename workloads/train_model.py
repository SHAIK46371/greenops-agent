"""A small but compute-heavy training job: logistic regression by gradient descent.

This stands in for a real ML training pipeline. Set WORK_SCALE to make it longer or shorter.
"""
import os

import numpy as np


def main():
    scale = float(os.environ.get("WORK_SCALE", "1"))
    rng = np.random.default_rng(42)
    n, d = int(60000 * scale), 120
    X = rng.normal(size=(n, d))
    true_w = rng.normal(size=d)
    y = (X @ true_w + rng.normal(scale=0.5, size=n) > 0).astype(float)
    w = np.zeros(d)
    for _ in range(400):
        p = 1 / (1 + np.exp(-(X @ w)))
        w -= 0.1 * (X.T @ (p - y)) / n
    accuracy = float((((X @ w) > 0) == (y > 0.5)).mean())
    return {"rows": n, "features": d, "accuracy": round(accuracy, 4)}


if __name__ == "__main__":
    print(main())
