# decision-model-pitch

Data for a pitch about decision models, based on the
[Jev Decision Index](https://huggingface.co/spaces/multimodalart/jev-decision-index) leaderboard.

## Interactive presentation

[Open the live presentation](https://dasheffie.github.io/decision-model-pitch/) or [download index.html](https://github.com/dasheffie/decision-model-pitch/raw/refs/heads/main/index.html) and open the file in a browser. The presentation works offline. Only the source links need a connection.

- **Cost & performance** compares the lowest compatible hourly GPU rental with the selected metric. Hover for a summary or select a point for prices, license terms and sources. Use the model count to search the plotted entries, including overlapping points.
- **Compare skills** shows up to three models on the same six axes. Select a model in each column. Use the left and right arrow keys to switch views.
- **Coverage** includes all 365 CSV rows. The chart uses the 347 rows with prices. The other 18 are listed separately and follow the same country and license filters.

The default view shows all eligible priced models. Turn off **Models off the frontier** to see only the frontier and d1-2B. The default filters exclude Chinese bases and any entry marked `Commercial use not allowed` or `Review needed` on either release. It keeps conditional licenses, including d1-2B’s revenue threshold. The frontier updates after these filters. It keeps the best result at each price only if it improves on all cheaper results. Exact ties stay together. The reference stays visible even when another model beats it.

### Publishing

On each push to `main`, [Publish presentation](.github/workflows/publish.yml) rebuilds the embedded data from the CSV and publishes `index.html` through the existing `gh-pages` branch. Edit the presentation on `main`. The [Actions tab](https://github.com/dasheffie/decision-model-pitch/actions) shows the refresh and the subsequent Pages deployment.

### Score sources

The default metric, `balanced_skill`, matches the index’s Full score for every CSV row. The index weights private tests of familiar skills at 60% and private tasks in new domains at 40%. The public alternative uses `public_only_score`. The area choices use the five public `*_skill` columns. Confidence error and median response time use `calibration_ece_pct` and `latency_median_ms` with lower values preferred.

The CSV does not contain the private breakdown. The [refresh script](scripts/refresh_presentation.py) joins the matching [index snapshot](https://huggingface.co/spaces/multimodalart/jev-decision-index/tree/344ca60cb325e76ebcf7014e4347e334e5cf74a6/data) by `engine`. It takes the two private component scores from `v03.json` and computes the five private area scores from `own.json` using the index’s [private chart calculation](https://huggingface.co/spaces/multimodalart/jev-decision-index/blob/344ca60cb325e76ebcf7014e4347e334e5cf74a6/index.html#L720). The sixth spoke uses the new-domain score, `eq.O`. Labels use the base lab, with the base publisher or repository owner as a fallback for the CSV’s `Other` group.

To update the offline copy on `main` after editing the CSV, run `python3 scripts/refresh_presentation.py` from the repository root. It verifies both downloads and checks every model’s Full and public scores before replacing the embedded data. For offline builds, use `--source-dir PATH` with the two original JSON files. A new index edition requires updating the pinned revision, checksums and snapshot notes.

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
