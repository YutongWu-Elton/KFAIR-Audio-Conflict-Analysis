# Paper results and artifact index

Paths below are relative links to the preserved experimental artifacts. Values in the submitted paper are rounded; the CSV/JSON files retain greater precision.

| Paper item | Experiment / analysis entry | Saved evidence |
| --- | --- | --- |
| Table 1: RAVDESS factorial | [runner](../root_scripts/run_kfair_factorial.py), [Base analysis](../code/analyze_base_factorial.py) | [Instruct effects](../results/statistics/kfair_factorial_effects.csv), [statistics](../results/statistics/kfair_factorial_statistics.csv), [Base effects](../results/statistics/kfair_base_factorial_effects.csv) |
| Table 1: TESS factorial | [runner](../root_scripts/run_tess_factorial.py), [analysis](../code/analyze_tess_factorial.py) | [Instruct effects](../results/statistics/tess_factorial_effects.csv), [Base effects](../results/statistics/tess_base_factorial_effects.csv) |
| Table 2: six-fold repair | [training](../code/run_actor_cv6.py), [portable verification](../scripts/reproduce_table2.py) | [aggregate](../results/statistics/actor_cv6_aggregate.csv), [predictions](../results/raw_predictions/actor_cv6_test_predictions.jsonl), [baseline](../results/raw_predictions/actor_cv6_baseline_predictions.jsonl) |
| Table 3: full EMIS | [runner](../code/run_emis_full1248.py) | [summary](../results/statistics/emis_full1248_summary.csv), [paired effects](../results/statistics/emis_full1248_paired_effects.csv) |
| Table 3 / Fig. 4b: distortions | [runner](../code/run_realistic_robustness.py) | [summary](../results/statistics/realistic_robustness_summary.csv), [provenance](../provenance/realistic_robustness_provenance.json) |
| Table 3: expanded ASR | [runner](../code/run_expanded_asr_preservation.py) | [summary](../results/statistics/expanded_asr_preservation_summary.csv) |
| Fig. 1: method schematic | Conceptual diagram of intervention and repair | No empirical measurements; the final paper figure source is not indexed in this release |
| Fig. 2: layer trace | [runner](../root_scripts/run_kfair_layer_trace.py), [analysis](../code/analyze_layer_trace.py) | [Instruct](../results/statistics/kfair_layer_trace_effects.csv), [Base](../results/statistics/kfair_base_layer_trace_effects.csv) |
| Fig. 3: decision-position patching | [runner](../code/run_decision_token_patching.py), [analysis](../code/analyze_decision_token_patching.py) | [statistics](../results/statistics/kfair_decision_token_patching_statistics.csv), [raw](../results/raw_predictions/kfair_decision_token_patching.jsonl) |
| Fig. 4a: layer sweep | [runner](../code/run_adapter_sweep.py) | [run summaries](../results/raw_predictions/adapter_sweep_summary.jsonl) |
| Qwen behavior and repair | [behavior](../code/run_qwen_behavioral_replication.py), [decision adapter](../code/run_qwen_adapter_replication.py), [matched controls](../code/run_qwen_parameter_matched_controls.py) | [behavior](../results/statistics/qwen_behavioral_statistics.csv), [decision comparison](../results/statistics/qwen_replication_comparison.csv), [matched summary](../results/statistics/qwen_parameter_matched_summary.csv) |

## Additional controls

- [Counterfactual ASR](../root_scripts/run_kfair_counterfactual_asr.py), [summary](../results/statistics/kfair_counterfactual_asr_summary.csv).
- [Stream controls](../root_scripts/run_kfair_controls.py), [summary](../results/statistics/kfair_controls_summary.csv).
- [Prompt/calibration/gate baselines](../code/run_practical_baselines.py), [summary](../results/statistics/practical_baselines_summary.json).
- [Clean TESS preservation](../code/run_stage3_tess_preservation.py), [summary](../results/statistics/stage3_tess_clean_summary.csv).

## Reading historical results

`heldout_actor_*` and `adapter_sweep_*` describe earlier selection-split experiments. `actor_cv6_*` is the final six-fold evaluation.
`emis_temporal_holdout_*` describes the earlier subset; `emis_full1248_*` is the full-corpus evaluation.
`stage3_noise_*` is the earlier noise experiment; `realistic_robustness_*` is the later real-distortion evaluation.
`expanded_asr_preservation_*` is the final 384-utterance preservation check.

Existing SVGs in [results/figures](../results/figures/) include development-stage figures. They should not automatically be treated as the exact camera-ready or submitted-paper figure assets. The table above maps the empirical evidence, not a claim that every final plotting source is packaged.
