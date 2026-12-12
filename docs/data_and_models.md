# Data and models

Original benchmark audio and full backbone weights are not distributed here. Obtain them from their original providers under the applicable terms.

| Resource | Role | Source |
| --- | --- | --- |
| RAVDESS | Controlled stream interventions and actor-held-out repair | [Dataset DOI](https://doi.org/10.1371/journal.pone.0196391) |
| TESS | Independent controlled speech evaluation and preservation | [Dataset DOI](https://doi.org/10.5683/SP2/E8H2MF) |
| EMIS | Explicit semantic–acoustic conflict and temporal holdout | [Recorded source](https://zenodo.org/records/19207001), [local provenance](../provenance/emis_full1248_provenance.json) |
| Kimi-Audio | Base/Instruct primary model | [Official code](https://github.com/MoonshotAI/Kimi-Audio) |
| Qwen2.5-Omni-7B | Behavioral and separately trained repair replication | [Official code](https://github.com/QwenLM/Qwen2.5-Omni) |

## Samples and splits

The four labels are neutral, happy, sad, and angry. Answer tokens A/B/C/D are encoding choices, distinct from the A/B source-emotion notation.

RAVDESS: normal intensity, first repetition, 24 actors × 2 sentences × 4 emotions = 192 utterances; six unordered emotion pairs per actor/sentence produce 288 pairs and 1,152 factorial cells. Core tracing/patching uses neutral–angry and happy–sad: 96 pairs, 384 cells, 192 off-diagonal cells.

Main repair CV: six contiguous blocks of four actors. Each block is tested once; the next block cyclically validates; the other four blocks train. Seeds: 20260903, 20260904, 20260905. Each fold has 768/192/192 training/validation/test cells. The historical selection split is actors 1–16/17–20/21–24.

TESS factorial: two speakers, 200 words, four labels, 2,400 pairs and 9,600 cells. Separate clean-transfer and ASR subsets must not be confused with this factorial set.

EMIS: 1,248 examples (936 conflict, 312 aligned), three generators, 26 texts, 10 voices. The earlier 192-example subset (144 conflict) is used for Qwen behavior and is not the final full-corpus Kimi evaluation.

See [manifests](../manifests/) and raw prediction identifiers for exact membership. Full EMIS checksums and generation metadata are in the provenance record.

## Model implementation and filesystem

The recorded Kimi upstream revision is `349251e1d8f4f98d58fda59246381faecd7392e0`; see [MODEL.md](../MODEL.md). Preserve local branch-control patches when reconstructing the experiment.

GPU scripts refer to local model caches and the historical project root `/root/autodl-tmp/kfair`. Inspect the selected runner and its imports before adapting paths. Qwen and Kimi may require different Transformers environments; do not assume one unpinned environment supports both.

Small repair checkpoints are described in [checkpoints/README.md](../checkpoints/README.md).
