# TACIT Target-Type Prediction

| Predictor | Cases | Accuracy |
|---|---:|---:|
| fingerprint_nearest_centroid | 3 | 0.000 |
| scalar_accuracy_floor | 3 | 0.667 |
| scalar_delta_u_sign | 3 | 1.000 |
| scalar_oracle_b0_rate | 3 | 0.667 |

| Heldout | Predictor | Prediction | True | Correct |
|---|---|---|---|---:|
| T4 | scalar_accuracy_floor | b0_fallback | b1_capture | 0 |
| T4 | scalar_oracle_b0_rate | b0_fallback | b1_capture | 0 |
| T4 | scalar_delta_u_sign | b1_capture | b1_capture | 1 |
| T4 | fingerprint_nearest_centroid | b0_fallback | b1_capture | 0 |
| T6 | scalar_accuracy_floor | b0_fallback | b0_fallback | 1 |
| T6 | scalar_oracle_b0_rate | b0_fallback | b0_fallback | 1 |
| T6 | scalar_delta_u_sign | b0_fallback | b0_fallback | 1 |
| T6 | fingerprint_nearest_centroid | b1_capture | b0_fallback | 0 |
| T7 | scalar_accuracy_floor | b0_fallback | b0_fallback | 1 |
| T7 | scalar_oracle_b0_rate | b0_fallback | b0_fallback | 1 |
| T7 | scalar_delta_u_sign | b0_fallback | b0_fallback | 1 |
| T7 | fingerprint_nearest_centroid | b1_capture | b0_fallback | 0 |
