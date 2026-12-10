# decision-model-pitch

Data for a pitch about decision models, based on the
[Jev Decision Index](https://huggingface.co/spaces/multimodalart/jev-decision-index) leaderboard.

## Contents

| Path | What it is |
|---|---|
| [`data/input/jev-decision-index-models.csv`](data/input/jev-decision-index-models.csv) | One row for each of the 365 models on the leaderboard, 55 columns (38 leaderboard fields, nine base model fields, four decision model fields and four GPU offer and cost fields). Snapshot of 2026-12-06 (Decision Index 0.4.1). |
| [`data/input/GPU_OFFERS.md`](data/input/GPU_OFFERS.md) | Lowest compatible GPU, advertised VRAM, hourly cost and rental cost per million decisions. Includes the [rebuild script](scripts/lowest_compatible_offer.py), five rental offers, model-specific inputs and results for all 365 entries. |
| [`data/input/PROVENANCE.md`](data/input/PROVENANCE.md) | Where the CSV came from, how it was built, column meanings, hashes and checks. |
| [`data/input/BASE_MODEL_ORIGINS.md`](data/input/BASE_MODEL_ORIGINS.md) | [Base model categories](data/input/BASE_MODEL_ORIGINS.md#base-model-categories), [lab counts and cutoff](data/input/BASE_MODEL_ORIGINS.md#base-model-labs), and origin sources for 85 named bases and 14 rows without a recorded base. |
| [`data/input/BASE_MODEL_LICENSES.md`](data/input/BASE_MODEL_LICENSES.md) | Base weight licenses, [commercial terms categories and distribution](data/input/BASE_MODEL_LICENSES.md#commercial-terms-categories), source pairs and exceptions. |
| [`data/input/DECISION_MODEL_LICENSES.md`](data/input/DECISION_MODEL_LICENSES.md) | Decision release licenses, [commercial terms categories and distribution](data/input/DECISION_MODEL_LICENSES.md#commercial-terms-categories), source pairs for all 365 engines and [verification limits](data/input/DECISION_MODEL_LICENSES.md#coverage). |

Check both sets of terms before commercial use. The two commercial terms category columns use the same six labels. Each describes its own release. A decision model can add restrictions, and a code license may cover only the inference engine. See [Crivo-1B, Jev and Gemma](data/input/BASE_MODEL_LICENSES.md).

## Data license

The source leaderboard states no license for its data. CSV columns 1–5 and 8–40 reproduce
that data, and the copyright stays with its owner. See
[`data/input/PROVENANCE.md`](data/input/PROVENANCE.md) for the source and how
to get the original file.
