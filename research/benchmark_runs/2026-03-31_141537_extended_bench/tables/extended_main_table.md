# Extended Benchmark Main Table

- Metrics per cell: `Utility / Regret / Fallback-Safe / Capture-Rate`
- All methods are evaluated on the same held-out target splits; tiny calibration uses `k=8` target examples and seeds `0,1,2,3,4,5,6,7,8,9`.
- `Fallback-Safe` = select `b0` when the oracle budget is `b0`; `Capture-Rate` = exact oracle-budget match on non-`b0` examples.

| Dataset | Method |  |
| --- | --- |  |
