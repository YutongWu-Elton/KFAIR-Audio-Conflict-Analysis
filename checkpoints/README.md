# Repair checkpoints

These files contain learned repair modules and associated training metadata, not full 7B backbones.

- `actor_cv6/`: 6 folds × 3 methods × 3 seeds = 54 final Kimi repair checkpoints.
- `qwen_adapter/`: Qwen decision adapters.
- `qwen_parameter_matched/`: Qwen full-sequence adapters and equal-parameter LoRA.
- Top-level sweep and held-out files: historical layer, loss and selection-split experiments.

Layer numbers and module placement follow the original experiment code. Use the matching runner's model construction and checkpoint loading implementation; these are not interchangeable Hugging Face backbone checkpoints or guaranteed PEFT adapter packages.

For external Kimi evaluations, use fold-6 models with the recorded seeds. See [paper results](../docs/paper_results.md), [data and splits](../docs/data_and_models.md), and [original training summaries](../results/statistics/actor_cv6_run_summary.jsonl).
