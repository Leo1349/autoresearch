# Refreshed Mixture Penalty Summary

| Metric | Value |
| --- | ---: |
| Protocol | S2 -> T4+T6+T7+T8 |
| b1-capture envs | T4 |
| p | 0.250 |
| Best unified policy | always_b0 |
| Best unified utility | -0.1097 |
| Oracle split utility | -0.1062 |
| Mixture penalty (utility) | 0.0035 |
| Best unified regret | 0.0788 |
| Oracle split regret | 0.0753 |
| Mixture penalty (regret) | 0.0035 |
| Lower bound | 0.0035 |
| Bound formula | p*delta_c = 0.250*0.0140 |
| Tightness ratio | 1.000x |

| Env | b0 utility | b1 utility | delta(b1-b0) | Oracle |
| --- | ---: | ---: | ---: | --- |
| T4 | -0.1048 | -0.0908 | +0.0140 | always_b1 |
| T6 | -0.0639 | -0.1190 | -0.0551 | always_b0 |
| T7 | -0.1626 | -0.1870 | -0.0244 | always_b0 |
| T8 | -0.1075 | -0.1650 | -0.0575 | always_b0 |
