# TACIT Target-Type Prediction

| Predictor | Cases | Accuracy |
|---|---:|---:|
| fingerprint_nearest_centroid | 5 | 0.000 |
| scalar_accuracy_floor | 5 | 0.800 |
| scalar_delta_u_sign | 5 | 1.000 |
| scalar_oracle_b0_rate | 5 | 0.800 |

| Heldout | Predictor | Prediction | True | Correct |
|---|---|---|---|---:|
| T1 | scalar_accuracy_floor | b0_fallback | b0_fallback | 1 |
| T1 | scalar_oracle_b0_rate | b0_fallback | b0_fallback | 1 |
| T1 | scalar_delta_u_sign | b0_fallback | b0_fallback | 1 |
| T1 | fingerprint_nearest_centroid | b1_capture | b0_fallback | 0 |
| T2 | scalar_accuracy_floor | b0_fallback | b0_fallback | 1 |
| T2 | scalar_oracle_b0_rate | b0_fallback | b0_fallback | 1 |
| T2 | scalar_delta_u_sign | b0_fallback | b0_fallback | 1 |
| T2 | fingerprint_nearest_centroid | b1_capture | b0_fallback | 0 |
| T4 | scalar_accuracy_floor | b0_fallback | b1_capture | 0 |
| T4 | scalar_oracle_b0_rate | b0_fallback | b1_capture | 0 |
| T4 | scalar_delta_u_sign | b1_capture | b1_capture | 1 |
| T4 | fingerprint_nearest_centroid | b0_fallback | b1_capture | 0 |
| T5 | scalar_accuracy_floor | b0_fallback | b0_fallback | 1 |
| T5 | scalar_oracle_b0_rate | b0_fallback | b0_fallback | 1 |
| T5 | scalar_delta_u_sign | b0_fallback | b0_fallback | 1 |
| T5 | fingerprint_nearest_centroid | b1_capture | b0_fallback | 0 |
| T6 | scalar_accuracy_floor | b0_fallback | b0_fallback | 1 |
| T6 | scalar_oracle_b0_rate | b0_fallback | b0_fallback | 1 |
| T6 | scalar_delta_u_sign | b0_fallback | b0_fallback | 1 |
| T6 | fingerprint_nearest_centroid | b1_capture | b0_fallback | 0 |
