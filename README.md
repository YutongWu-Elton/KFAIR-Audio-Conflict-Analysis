# K-FAIR

**Factorial Intervention, Causal Localization, and Parameter-Efficient Repair of Semantic–Prosodic Conflict in a Dual-Stream Audio LLM**

Yutong Wu and Fan Zhang

Research code and artifacts accompanying the manuscript submitted to **ICASSP 2027**. Submission does not imply acceptance. See [citation metadata](CITATION.cff).

K-FAIR studies how Kimi-Audio uses its discrete and continuous audio representations for emotion recognition. It combines controlled stream interventions, layer-wise readouts, activation patching, and small frozen-backbone repair modules. Qwen2.5-Omni provides an additional behavioral and repair evaluation.

## Method and scope

1. **Intervene on native streams.** Combine representations from same-speaker, same-text recordings with different emotions in a 2×2 design.
2. **Trace and intervene on hidden states.** Use logit lens and decision-position activation patching to examine where changes affect the emotion readout.
3. **Train a small repair.** Add a rank-8 residual adapter at one layer while freezing the backbone; compare against equal-parameter LoRA and simpler baselines.
4. **Evaluate beyond the training split.** Use six-fold actor validation, external EMIS evaluation, realistic audio distortions, ASR checks, and a second model.

The controlled RAVDESS/TESS combinations are **stream-source emotion conflicts**, not different lexical meanings: their text is held fixed, and neither stream is a pure semantic/prosodic representation. EMIS separately tests explicit semantic–prosodic conflicts. See [interpretation and limitations](docs/limitations.md).

## Experimental workflow

```mermaid
flowchart LR
    A[Same-speaker, same-text emotion pairs] --> B[2 x 2 native-stream intervention]
    B --> C[Layer readouts and activation patching]
    C --> D[Frozen-backbone repair]
    D --> E[Actor cross-validation]
    D --> F[External EMIS evaluation]
    D --> G[Distortions and ASR preservation]
    H[Qwen behavioral replication] --> I[Qwen repair and matched controls]
```

## Main results

RAVDESS six-fold held-out-actor evaluation, all 24 actors. Seeds are averaged within each fold before computing mean ± sample SD across six folds. Values are percentages.

| Method | Trainable parameters | Emotion accuracy | Conflict acoustic following |
| --- | ---: | ---: | ---: |
| Frozen Kimi-Audio | 0 | 43.7 ± 9.2 | 42.5 |
| Decision adapter, layer 25 | 57,344 | 75.5 ± 11.0 | 76.0 |
| Full-sequence adapter, layer 22 | 57,344 | 76.1 ± 6.3 | 75.9 |
| LoRA, layer 22 | 57,344 | 78.0 ± 10.3 | 78.0 |

Source: [saved aggregate](results/statistics/actor_cv6_aggregate.csv). Recompute it from predictions with the command below. Earlier single-split results are historical experiments, not the main six-fold estimates.

- **External evaluation:** on 936 conflict cases within the 1,248-example EMIS set, acoustic following increases from 43.6% to 49.2% with the decision adapter; full-sequence adapter and LoRA reach 47.0% and 47.8%.
- **Preservation:** expanded ASR evaluation covers 192 RAVDESS and 192 TESS utterances; the largest reported micro-WER change is 0.35 percentage points.
- **Robustness:** evaluations include measured room reverberation, real noise, and G.711 processing.
- **Second model:** separately trained Qwen repairs improve the tested RAVDESS split; EMIS zero-shot transfer remains weak. Qwen causal localization was not reproduced.

LoRA has the highest six-fold mean accuracy. The study does not establish that causal localization is necessary for repair or that the selected layers are uniquely optimal.

## Quick start: verify Table 2 without a GPU

Requires Python 3.9+ and only its standard library. No audio or model download is needed.

```bash
git clone https://github.com/YutongWu-Elton/KFAIR-Audio-Conflict-Analysis.git
cd KFAIR-Audio-Conflict-Analysis
python scripts/reproduce_table2.py --check
python scripts/check_repository.py
```

This recomputes all Table 2 metrics from 11,520 saved prediction records and checks them against the archived aggregate. It prints the table and writes nothing by default. To export:

```bash
python scripts/reproduce_table2.py --check --output /path/to/table2.csv
```

## Reproduce the experiments

- [Environment, GPU workflow, and experiment entry points](docs/reproduction.md)
- [Paper table/figure to artifact mapping](docs/paper_results.md)
- [Data, model sources, and evaluation splits](docs/data_and_models.md)
- [Checkpoint inventory and usage](checkpoints/README.md)
- [Artifact provenance](provenance/README.md)

The original experiments used an NVIDIA A800 80 GB. The GPU scripts retain the historical filesystem layout; their requirements and path adaptation are documented explicitly. The portable CPU verifier above is independent of that layout.

## Repository layout

| Directory | Contents |
| --- | --- |
| `code/` | [Source guide](code/README.md), project runners and attributed Kimi implementation |
| `root_scripts/` | Original stream-intervention runners and patches |
| `scripts/` | Portable result verification tools |
| `environment/` | Recorded dependency specifications |
| `manifests/` | Sample lists and pairing records |
| `checkpoints/` | Small learned adapters and LoRA modules, not backbone weights |
| `results/` | Statistics, per-example predictions, figures, and execution logs |
| `docs/` | Paper-oriented reproduction and interpretation guides |
| `provenance/` | Source revisions and artifact integrity records |
| `reports/`, `archive/` | Historical experimental records; not the main result specification |

## Citation

```bibtex
@unpublished{wu2026kfair,
  title = {K-FAIR: Factorial Intervention, Causal Localization, and Parameter-Efficient Repair of Semantic–Prosodic Conflict in a Dual-Stream Audio LLM},
  author = {Wu, Yutong and Zhang, Fan},
  year = {2026},
  note = {Manuscript submitted to ICASSP 2027},
  url = {https://github.com/YutongWu-Elton/KFAIR-Audio-Conflict-Analysis}
}
```

## License and acknowledgments

See [LICENSE_NOTICE.md](LICENSE_NOTICE.md) and [third-party provenance](MODEL.md). A repository-wide open-source license has not yet been granted; public availability does not override upstream or dataset terms.

This work is supported by the National Natural Science Foundation of China (Grant No. 62372409).

For reproducibility questions, open a GitHub issue with the experiment, environment, command, and error or discrepancy.
