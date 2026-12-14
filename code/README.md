# Source code

This directory contains the modified Kimi-Audio implementation and K-FAIR experiment runners.

## K-FAIR experiments

| Experiment | Entry point |
| --- | --- |
| Actor cross-validation | `run_actor_cv6.py`, `analyze_actor_cv6.py` |
| Decision-position patching | `run_decision_token_patching.py`, `analyze_decision_token_patching.py` |
| Repair selection and baselines | `run_adapter_sweep.py`, `run_practical_baselines.py` |
| External EMIS evaluation | `run_emis_full1248.py`, `validate_emis_full1248.py` |
| Qwen replication | `run_qwen_behavioral_replication.py`, `run_qwen_adapter_replication.py`, `run_qwen_parameter_matched_controls.py` |
| Distortions and ASR | `run_realistic_robustness.py`, `run_expanded_asr_preservation.py` |

The initial native-stream factorial runners are in [root_scripts](../root_scripts/). See the [reproduction guide](../docs/reproduction.md) for environments, dependencies and runtime paths, and the [results index](../docs/paper_results.md) for saved evidence.

## Upstream implementation

`kimia_infer/`, `finetune_codes/`, `infer.py`, `finetune.py`, model assets and packaging originate from MoonshotAI/Kimi-Audio. Some inference files include project intervention hooks. Their original authorship and notices are retained.

- [Original upstream README](README.upstream.md)
- [Pinned upstream revision](../provenance/UPSTREAM_COMMIT.txt)
- [Recorded implementation changes](../provenance/LOCAL_CHANGES.patch)
- [Model attribution](../MODEL.md)

The existing package layout is retained for compatibility with experiment imports.
