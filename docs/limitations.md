# Interpretation and limitations

## What is measured

The 2×2 design swaps native discrete and continuous representations between same-text emotional recordings. It estimates stream intervention effects on an emotion log-probability contrast. Neither stream is pure; in particular, the source emotion of the discrete stream is not a change in lexical meaning. Historical fields named `discrete_label`, `semantic_follow`, or “lexical” on RAVDESS/TESS must be interpreted in this light.

EMIS contains explicit semantic–acoustic disagreement and is a separate evaluation setting. Positive external repair gains do not by themselves establish that identical causal mechanisms were localized on EMIS.

MEC is an average readout effect, not the fraction of all internal emotion information. Emotion pairs can have different or reversed effects. Resampling continuous features to discrete length may alter timing.

## Causal localization and repair

Patching establishes sensitivity to a specified hidden-state replacement. It does not identify every causal component, prove necessity of the entire layer interval, or prove a uniquely optimal adapter location. Useful adapters outside the highlighted region and strong equal-parameter LoRA results are included.

Base/Instruct comparisons describe differences between checkpoints under the tested readout; they do not fully isolate every effect of post-training.

## Evaluation limits

- RAVDESS uses 24 actors but only two fixed sentences.
- TESS has two speakers; absence from disclosed fine-tuning data does not establish absence from pre-training.
- EMIS is synthetic and postdates the initial Kimi weights; it is not natural conversation.
- Repair layers were fixed after a selection split, not selected through nested cross-validation.
- Qwen uses four test actors and demonstrates in-domain repair; full factorial/patching replication and strong external transfer are not established.
- Expanded ASR checks cover 384 utterances, not unrestricted recognition across all domains.
- Robustness and external evaluations use the documented fold-6 checkpoints, not all CV folds.

## Versioning

The submitted manuscript and original results remain historical records. This repository's documentation clarifies experimental scope without changing predictions or retrospectively replacing reported values.
