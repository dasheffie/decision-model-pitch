# decision-model-pitch

Data for a pitch about decision models, based on the
[Jev Decision Index](https://huggingface.co/spaces/multimodalart/jev-decision-index) leaderboard.

## Contents

| Path | What it is |
|---|---|
| [`data/input/jev-decision-index-models.csv`](data/input/jev-decision-index-models.csv) | One row for each of the 365 models on the leaderboard, 45 columns (38 leaderboard fields plus base model country, license, commercial terms, category, component obligations and two source URLs). Snapshot of 2026-12-06 (Decision Index 0.4.1). |
| [`data/input/PROVENANCE.md`](data/input/PROVENANCE.md) | Where the CSV came from, how it was built, column meanings, hashes and checks. |
| [`data/input/BASE_MODEL_ORIGINS.md`](data/input/BASE_MODEL_ORIGINS.md) | Primary and confirming sources for 85 distinct base models and the 14 rows with no recorded base. |
| [`data/input/BASE_MODEL_LICENSES.md`](data/input/BASE_MODEL_LICENSES.md) | Base weight licenses, [commercial terms categories and distribution](data/input/BASE_MODEL_LICENSES.md#commercial-terms-categories), source pairs and exceptions. |

The commercial terms categories describe base weights. For a decision model, also check its own license. See [Crivo-1B, Jev and Gemma](data/input/BASE_MODEL_LICENSES.md).

## Data license

The source leaderboard states no license for its data. The first 38 CSV columns reproduce
that data, and the copyright stays with its owner. See
[`data/input/PROVENANCE.md`](data/input/PROVENANCE.md) for the source and how
to get the original file.
