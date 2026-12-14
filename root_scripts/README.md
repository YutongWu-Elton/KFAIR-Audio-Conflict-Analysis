# Native-stream experiments

These runners implement the initial Kimi stream interventions and controls.

| Purpose | Runner |
| --- | --- |
| RAVDESS factorial intervention | `run_kfair_factorial.py` |
| TESS factorial intervention | `run_tess_factorial.py` |
| Layer-wise readouts | `run_kfair_layer_trace.py` |
| Counterfactual transcription | `run_kfair_counterfactual_asr.py` |
| Distribution and stream controls | `run_kfair_controls.py` |
| Initial activation patching | `run_activation_patching.py` |

The later decision-token patching and repair experiments live in [code](../code/). The patch files document modifications to upstream inference. Other runners are earlier interface, ablation and ASR checks.

Follow the [environment and execution guide](../docs/reproduction.md). These scripts use the historical runtime tree and must have paths configured before GPU execution.
