# Objective Robustness Analyses

Generated from existing source-target prediction artifacts. Accuracy columns are the actual budget-level answer accuracies in the prediction rows, not oracle-budget rates.

## holdout_explicit

Prediction artifact: `research\router_baselines\2026-03-30_source_target_s2only_qwen_l256_t4_t6_t7_balanced_explicit\source_target_predictions.jsonl`

### Lambda Sensitivity

| environment | accuracy_b0 | accuracy_b1 | delta_accuracy | delta_cost | lambda_flip | delta_utility_at_artifact_lambda | type_at_lambda_0.001 | type_at_lambda_0.002 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T4 | 0.007812 | 0.214844 | 0.207031 | 88.6094 | 0.002336 | 0.118422 | b1_capture | b1_capture |
| T6 | 0.054688 | 0.070312 | 0.015625 | 70.6836 | 0.000221 | -0.055059 | b0_fallback | b0_fallback |
| T7 | 0 | 0.070312 | 0.070312 | 94.7305 | 0.000742 | -0.024418 | b0_fallback | b0_fallback |

### Pool2 Leave-One-Environment Robustness

Macro best unified is `always_b1` (utility -0.097436, regret 0.129507); target-wise split reaches utility -0.070944, regret 0.103014; mixture penalty is 0.026492 utility / 0.026492 regret.

| removed_environment | remaining_environments | best_unified_policy | utility_mixture_penalty | regret_mixture_penalty | environment_best_policy |
| --- | --- | --- | --- | --- | --- |
| T4 | T6,T7 | always_b0 | 0 | 0 | T6:always_b0;T7:always_b0 |
| T6 | T4,T7 | always_b1 | 0.012209 | 0.012209 | T4:always_b1;T7:always_b0 |
| T7 | T4,T6 | always_b1 | 0.027529 | 0.027529 | T4:always_b1;T6:always_b0 |

### All-Policy Leave-One-Environment Robustness

Macro best unified is `delta_support_guard_b0_b1` (utility -0.08998, regret 0.122051); target-wise split reaches utility -0.067467, regret 0.099538; mixture penalty is 0.022513 utility / 0.022513 regret.

| removed_environment | remaining_environments | best_unified_policy | utility_mixture_penalty | regret_mixture_penalty | environment_best_policy |
| --- | --- | --- | --- | --- | --- |
| T4 | T6,T7 | always_b0 | 0.00484 | 0.00484 | T6:always_b0;T7:group_robust_value_risk_fallback |
| T6 | T4,T7 | group_robust_value_risk_fallback | 0.007064 | 0.007064 | T4:delta_threshold_b0_b1;T7:group_robust_value_risk_fallback |
| T7 | T4,T6 | delta_threshold_b0_b1 | 0.027154 | 0.027154 | T4:delta_threshold_b0_b1;T6:always_b0 |

## mixed_main

Prediction artifact: `research\router_baselines\2026-03-30_source_target_qwen_l256_t1_t2_t4_t5_t6_balanced\source_target_predictions.jsonl`

### Lambda Sensitivity

| environment | accuracy_b0 | accuracy_b1 | delta_accuracy | delta_cost | lambda_flip | delta_utility_at_artifact_lambda | type_at_lambda_0.001 | type_at_lambda_0.002 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T1 | 0.003906 | 0.042969 | 0.039062 | 96 | 0.000407 | -0.056938 | b0_fallback | b0_fallback |
| T2 | 0.1875 | 0.191406 | 0.003906 | 88.5742 | 4.4e-05 | -0.084668 | b0_fallback | b0_fallback |
| T4 | 0.007812 | 0.214844 | 0.207031 | 88.6094 | 0.002336 | 0.118422 | b1_capture | b1_capture |
| T5 | 0.003906 | 0.042969 | 0.039062 | 96 | 0.000407 | -0.056938 | b0_fallback | b0_fallback |
| T6 | 0.054688 | 0.070312 | 0.015625 | 70.6836 | 0.000221 | -0.055059 | b0_fallback | b0_fallback |

### Pool2 Leave-One-Environment Robustness

Macro best unified is `always_b0` (utility -0.079633, regret 0.097773); target-wise split reaches utility -0.055948, regret 0.074089; mixture penalty is 0.023684 utility / 0.023684 regret.

| removed_environment | remaining_environments | best_unified_policy | utility_mixture_penalty | regret_mixture_penalty | environment_best_policy |
| --- | --- | --- | --- | --- | --- |
| T1 | T2,T4,T5,T6 | always_b0 | 0.029605 | 0.029605 | T2:always_b0;T4:always_b1;T5:always_b0;T6:always_b0 |
| T2 | T1,T4,T5,T6 | always_b0 | 0.029605 | 0.029605 | T1:always_b0;T4:always_b1;T5:always_b0;T6:always_b0 |
| T4 | T1,T2,T5,T6 | always_b0 | 0 | 0 | T1:always_b0;T2:always_b0;T5:always_b0;T6:always_b0 |
| T5 | T1,T2,T4,T6 | always_b0 | 0.029605 | 0.029605 | T1:always_b0;T2:always_b0;T4:always_b1;T6:always_b0 |
| T6 | T1,T2,T4,T5 | always_b0 | 0.029605 | 0.029605 | T1:always_b0;T2:always_b0;T4:always_b1;T5:always_b0 |

### All-Policy Leave-One-Environment Robustness

Macro best unified is `delta_support_guard_b0_b1` (utility -0.075245, regret 0.093386); target-wise split reaches utility -0.055948, regret 0.074089; mixture penalty is 0.019297 utility / 0.019297 regret.

| removed_environment | remaining_environments | best_unified_policy | utility_mixture_penalty | regret_mixture_penalty | environment_best_policy |
| --- | --- | --- | --- | --- | --- |
| T1 | T2,T4,T5,T6 | delta_support_guard_b0_b1 | 0.024121 | 0.024121 | T2:always_b0;T4:always_b1;T5:always_b0;T6:always_b0 |
| T2 | T1,T4,T5,T6 | delta_support_guard_b0_b1 | 0.014934 | 0.014934 | T1:always_b0;T4:always_b1;T5:always_b0;T6:always_b0 |
| T4 | T1,T2,T5,T6 | always_b0 | 0 | 0 | T1:always_b0;T2:always_b0;T5:always_b0;T6:always_b0 |
| T5 | T1,T2,T4,T6 | delta_support_guard_b0_b1 | 0.024121 | 0.024121 | T1:always_b0;T2:always_b0;T4:always_b1;T6:always_b0 |
| T6 | T1,T2,T4,T5 | delta_support_guard_b0_b1 | 0.016835 | 0.016835 | T1:always_b0;T2:always_b0;T4:always_b1;T5:always_b0 |

