# Reproduction guide

## 1. CPU-only verification

Python 3.9+; no third-party packages required:

```bash
python scripts/reproduce_table2.py --check
```

This loads baseline and repair predictions, validates fold/sample counts and seed coverage, calculates correctness against the acoustic target, averages seeds within each fold, and computes mean and sample SD across folds. It compares the resulting metrics with the recorded aggregate and exits nonzero on disagreement. By default it writes no files.

## 2. GPU environment

Original hardware: NVIDIA A800 80 GB PCIe. Dependency records:

- [requirements.txt](../environment/requirements.txt)
- [pyproject.toml](../environment/pyproject.toml)
- [pip_freeze.txt](../environment/pip_freeze.txt)

These are historical environment records, not a newly tested universal lockfile. CUDA/PyTorch/FlashAttention compatibility matters. Start with a separate environment and the recorded dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r environment/requirements.txt
```

Qwen runners use Qwen2.5-Omni-specific Transformers classes. Inspect the detailed [high-priority experiment report](../reports/cross_validation_and_qwen_details_zh.md) for the original model-specific setup before running them. The documentation refresh was validated without a GPU; full training was not rerun.

## 3. Data and runtime layout

Acquire original audio and model weights as described in [data_and_models.md](data_and_models.md). Do not run historical jobs against valuable existing outputs without first selecting a separate runtime workspace.

The historical layout is:

```text
/root/autodl-tmp/kfair/
  code/       # modified Kimi source and later experiment scripts
  data/       # original audio and input manifests
  models/     # model files where required by runners
  cache/      # local model/tokenizer caches
  outputs/    # runtime predictions, summaries and checkpoints
```

The published repository intentionally separates `results/raw_predictions/`, `results/statistics/`, and `checkpoints/`; it is not a drop-in copy of this runtime tree. For a fresh machine, either reconstruct that layout or adapt path constants in the selected runner and imported helpers. Keep a record of changed paths. Checkpoint locations recorded in historical JSON are original locations, not portable download URLs.

## 4. Experiment entry points

After preparing data, weights, dependencies and path constants, run from the repository root with the modified Kimi source on the Python path:

```bash
export PYTHONPATH="$PWD/code:$PWD/root_scripts:${PYTHONPATH:-}"
python root_scripts/run_kfair_factorial.py
python root_scripts/run_tess_factorial.py
python root_scripts/run_kfair_layer_trace.py
python code/run_decision_token_patching.py
python code/run_actor_cv6.py
python code/run_emis_full1248.py
python code/run_realistic_robustness.py
python code/run_expanded_asr_preservation.py
```

These are separate experiments, not a single unconditional shell recipe. Later evaluations depend on the documented trained checkpoints. Scripts may resume existing outputs. Inspect each script before launching; do not assume a `--help` option exists.

Qwen entry points, using its compatible environment:

```bash
python code/run_qwen_behavioral_replication.py
python code/run_qwen_adapter_replication.py
python code/run_qwen_parameter_matched_controls.py
```

Consult [paper_results.md](paper_results.md) for corresponding outputs and analysis scripts. Base/Instruct variants and historical one-off settings are documented in the scripts and [technical reports](../reports/README.md); a unified configuration-driven GPU launcher is not claimed.

## 5. Reporting protocol

For six-fold results, average three seeds inside each fold, then report mean ± SD across six folds. Do not treat repeated cells or seeds as independent actors. External Kimi evaluations use fixed fold-6 checkpoints. Distinguish accuracy on all cells from acoustic following on conflict cells.

When reporting a reproduction, include repository commit, model revision, environment, split, seeds, and any changed preprocessing or paths.
