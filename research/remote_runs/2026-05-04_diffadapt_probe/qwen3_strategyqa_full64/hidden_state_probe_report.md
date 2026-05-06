# DiffAdapt-Style Hidden-State Probe

This is a transparent approximation, not an official DiffAdapt reproduction.
It uses final-layer last-prompt-token hidden states from a prefill-only forward pass.

## Result

| Policy | Count | Mean Utility | Mean Regret | Mean Accuracy | Mean Cost | Oracle Match | Best Enabled Acc | B1 Rate |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| diffadapt_style_hidden_probe_b0_b1 | 64 | 0.005 | 0.335 | 0.156 | 151.0 | 0.359 | 0.484 | 0.469 |

## Boundary

- Source-only ridge probe on hidden states.
- Selects B0 vs B1; it does not implement DiffAdapt's full Easy/Normal/Hard strategy family.
- Does not use layer search, reasoning-trace entropy, or generation-time dynamic control.
