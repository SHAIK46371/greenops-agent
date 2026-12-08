# Results summary

Means over the logged runs in `results/runs.csv`. Energy is a CodeCarbon estimate.

| Workload | Condition | Grid gCO2/kWh | Runs | Mean seconds | Mean energy (Wh) | Mean est. CO2 (g) |
| --- | --- | --- | --- | --- | --- | --- |
| efficient_report | after refactor | 350 | 5 | 1.01 | 0.0033 | 0.0012 |
| inefficient_report | before refactor | 350 | 5 | 1.35 | 0.0042 | 0.0015 |
| train_model | deferred to low-carbon grid | 80 | 5 | 11.18 | 0.0789 | 0.0063 |
| train_model | run on high-carbon grid | 350 | 5 | 11.19 | 0.0785 | 0.0275 |
