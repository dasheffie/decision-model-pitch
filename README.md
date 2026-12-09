# decision-model-pitch

Data for a pitch about decision models, based on the
[Jev Decision Index](https://huggingface.co/spaces/multimodalart/jev-decision-index) leaderboard.

## Contents

| Path | What it is |
|---|---|
| `data/input/jev-decision-index-models.csv` | One row for each of the 365 models on the leaderboard, 38 columns (scores by area, calibration, latency, model metadata). Snapshot of 2026-12-06 (Decision Index 0.4.1). |
| `data/input/PROVENANCE.md` | Where the CSV came from, how it was built, column meanings, hashes and checks. |

## Data license

The source leaderboard states no license for its data. The CSV is a copy of
that data, and the copyright stays with its owner. See
[`data/input/PROVENANCE.md`](data/input/PROVENANCE.md) for the source and how
to get the original file.
