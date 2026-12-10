# Provenance: jev-decision-index-models.csv

## Current CSV

The CSV has 365 data rows and 55 columns. Columns 1–5 and 8–40 retain the values, order and formatting in [the original commit](https://github.com/dasheffie/decision-model-pitch/blob/d6cae56cfab18d7f7081e029924d93ee509a7b88/data/input/jev-decision-index-models.csv).

- **Size:** 311,159 bytes (UTF-8, no byte order mark, LF line endings)
- **SHA-256:** `2c9181eae14b888ef49aa2ff10c094c3736b3b65b37fb274345a893432c4c67c`
- **Base models** — 355 rows have a country and 362 have a license value. All 365 rows have a base model category, a lab label, a commercial terms category, terms or an explanation, and both primary source URLs.
- **Decision models** — All 365 rows have a license or status, a commercial terms summary, a category and a primary URL. See [evidence coverage](DECISION_MODEL_LICENSES.md#coverage) for the scope of each result.
- **GPU offers** — 347 rows have a GPU, numeric VRAM capacity and both USD rental costs. The other 18 have an explicit status and empty capacity and cost fields.

On 2026-12-10, `base_model_category` was inserted immediately after `base_model` in the [49-column CSV](https://github.com/dasheffie/decision-model-pitch/blob/e58ecbe6f7147cdb2f68ddd0208be2abc2b4bdf0/data/input/jev-decision-index-models.csv). Removing columns 6, 7 and 52–55 from the current CSV reproduces that file byte for byte. To reproduce the categories, match the [named bases](BASE_MODEL_ORIGINS.md#named-base-models) by exact `base_model`. For the 14 blank cells, match the [remaining entries](BASE_MODEL_ORIGINS.md#rows-with-no-recorded-base-model) by `engine`. Keep `base_model` unchanged.

On 2026-12-10, `base_model_lab` was inserted after `base_model_category` in the [50-column CSV](https://github.com/dasheffie/decision-model-pitch/blob/9fddf06f196717a728f1b335424e4a966b35e5f9/data/input/jev-decision-index-models.csv). Removing columns 7 and 52–55 reproduces that file byte for byte. Count exact nonempty `base_model` values across all 365 rows. Assign the lab for each checkpoint with five or more occurrences. Use `Other` for all other rows, including the 14 blank base names.

On 2026-12-09, two country columns were appended using the [base model research](BASE_MODEL_ORIGINS.md). Use the same matching keys as for the categories. Copy the country and the primary link target. A dash in the country column means an empty cell.

| Column | Meaning |
|---|---|
| base_model_category | Primary function of the base checkpoint, or its status when there is no single identified checkpoint. See the [nine categories and distribution](BASE_MODEL_ORIGINS.md#base-model-categories). |
| base_model_lab | Organization or project that released the base checkpoint, grouped by the [five-row cutoff](BASE_MODEL_ORIGINS.md#base-model-labs). |
| base_model_country | Country of the base model developer. Joint releases can have two countries separated by ` / `. Empty if unresolved or inapplicable. |
| base_model_country_source_url | Primary evidence for the country or, when the base is missing or unresolved, the source used to assess it. |

On 2026-12-09, three license columns were appended to [the 40-column CSV](https://github.com/dasheffie/decision-model-pitch/blob/2f34e3b80de1791832d68f71530aee58240945cf/data/input/jev-decision-index-models.csv). All earlier fields remain unchanged. The [license research](BASE_MODEL_LICENSES.md) records the primary and confirming evidence by `base_model`, or by `engine` when `base_model` is empty.

| Column | Meaning |
|---|---|
| base_model_license | License of the base weights. Empty for Jev 1.13, Prumo and Zev. For ensembles, see the component notes. |
| base_model_commercial_terms | Summary of permissions, restrictions and material conditions, or the reason a license cannot be assigned. A fine-tune or API can have separate terms. |
| base_model_commercial_terms_category | One of six categories derived from the adjacent commercial terms. See the [classification rules and distribution](BASE_MODEL_LICENSES.md#commercial-terms-categories). |
| base_model_obligations | Additional MIT or Apache-2.0 component notices for 20 rows. Empty when no separate notice was recorded. Primary license conditions remain in `base_model_commercial_terms`. |
| base_model_license_source_url | Publisher’s license, model card or documentation used to assess the base. |

On 2026-12-09, the commercial terms category was inserted after `base_model_commercial_terms` in the [43-column CSV](https://github.com/dasheffie/decision-model-pitch/blob/8fc53c084b1887153c9d7718b5e2fa347899c70a/data/input/jev-decision-index-models.csv). Each distinct summary maps to one category. The original 43 fields and row order remain unchanged.

The [eight-category version](https://github.com/dasheffie/decision-model-pitch/blob/bd37f684e832c6f1a6bd1c8f359dfaa1efa5d466/data/input/jev-decision-index-models.csv) separated 20 rows with additional notices. Those rows now use `No commercial restrictions` and list their [component notices](BASE_MODEL_LICENSES.md#component-notices) in `base_model_obligations`. Jev 1.13 is grouped under `Commercial use not allowed` for self-hosted weights. Its paid API remains available. The [Jev and Gemma notes](BASE_MODEL_LICENSES.md#jev-and-gemma) explain these cases.

## Decision model fields

On 2026-12-09, three fields were appended to the [45-column CSV](https://github.com/dasheffie/decision-model-pitch/blob/5ad300fb04f46ca82b2c93ca3c51ca597005adf1/data/input/jev-decision-index-models.csv). All 365 data rows retain the original order and all 45 existing fields. The [decision model research](DECISION_MODEL_LICENSES.md) identifies the primary and second sources by exact `engine`. Use the decision release, version and artifact to assess terms. Several releases can share a base and have different licenses.

| Column | Meaning |
|---|---|
| decision_model_license | License or status for the decision release. A code qualifier limits the finding to the implementation. Reported licenses require direct verification. |
| decision_model_commercial_terms | Commercial permissions, key restrictions and obligations, or an explanation of unresolved rights. Read alongside the applicable base terms. |
| decision_model_commercial_terms_category | One of the six base model category labels, assigned from the decision release’s own license and terms. See [classification rules and distribution](DECISION_MODEL_LICENSES.md#commercial-terms-categories). |
| decision_model_license_source_url | Primary release license, model card, project documentation or service terms. For unresolved or indirectly reported terms, this identifies the publisher or release to check. |

On 2026-12-10, `decision_model_commercial_terms_category` was inserted immediately after `decision_model_commercial_terms` in the [48-column CSV](https://github.com/dasheffie/decision-model-pitch/blob/f77885cb5f79c1e0a02c754c6e59a1cc56370739/data/input/jev-decision-index-models.csv). Each of the 42 distinct pairs of `decision_model_license` and `decision_model_commercial_terms` maps to one category. This change preserved all 48 existing fields and the original row order.

## Lowest compatible offer

On 2026-12-10, two fields were appended to the [51-column CSV](https://github.com/dasheffie/decision-model-pitch/blob/1a2b3a1955e245d678d1efdb951ebf5d736d86f4/data/input/jev-decision-index-models.csv). The two cost fields were then appended to the [53-column CSV](https://github.com/dasheffie/decision-model-pitch/blob/f24f1f871d553ed700d23a5ce5655709e9bfafd1/data/input/jev-decision-index-models.csv). Removing columns 54 and 55 reproduces that version byte for byte. Removing columns 52–55 reproduces the 51-column version. The [calculation and sources](GPU_OFFERS.md) document the published self-hosted budget screen, the 20% runtime reserve, exceptions, validation and reproduction commands.

| Column | Meaning |
|---|---|
| lowest_compatible_offer_gpu | Lowest hourly rental that passes the screen for the decision model. Values without a GPU are `No fit`, `No GPU required` and `Hosted API only`. |
| lowest_compatible_offer_ram_gb | Advertised GPU memory in decimal GB. Empty when no offer applies. |
| hourly_cost_usd | Hourly rental rate in USD for the selected GPU. Empty when there is no offer. |
| cost_per_1m_decisions_usd | Estimated USD rental cost per million successful decisions at 10 decisions per busy second and 50% utilization. Empty when there is no offer. |

## Original browser export

The following summary and extraction code describe the 38-column browser export. The initial Git commit used uppercase `TRUE` and `FALSE` and added a final LF. That version has 110,514 bytes and SHA-256 `d9444e51bbc7b9e3ae00a6e26a6f2a74d65ca70fb87f51b788fdb8927d2027d8`. Lowercasing the Boolean field and removing the final LF reproduces the export hash below.

- **File:** `jev-decision-index-models.csv`
- **Content:** one row for each of the 365 models in the Jev Decision Index leaderboard, with 38 columns.
- **Size:** 110,513 bytes (UTF-8, no byte order mark, LF line endings)
- **SHA-256:** `e15b8573edf3f0acf569118cbd4847ed2c176710c52b21d54fd4a8db31aaecc6`
- **Created:** 2026-12-09, about 22:31 UTC (15:31 America/Phoenix)
- **Created by:** Claude (Anthropic AI assistant), on request of the user, in the user's Chrome browser.

## Source

| Item | Value |
|---|---|
| Website | https://huggingface.co/spaces/multimodalart/jev-decision-index |
| Space owner | multimodalart |
| Source file | `data/index.json` in the Space repository |
| Source URL | https://huggingface.co/spaces/multimodalart/jev-decision-index/resolve/main/data/index.json |
| Space commit (revision) | `344ca60cb325e76ebcf7014e4347e334e5cf74a6` |
| Space last modified | 2026-12-06T14:16:13Z |
| Source file size | 4,954,524 bytes |
| Source file SHA-256 | `67e8cd57283a21cff2e2d1f181772eed2733a476f780ad0de93379cd1504c1f0` |
| `generated_utc` (in the file) | 2026-12-06T14:10:12Z |
| Index label | Decision Index 0.4.1 |
| Edition | release-v4 |
| Jev version | jev-1.14.0 |

The source file is a static file in the Space. It is not a documented API. Its structure can change without notice.

To get the same source file, use the commit in place of `main`:

```
https://huggingface.co/spaces/multimodalart/jev-decision-index/resolve/344ca60cb325e76ebcf7014e4347e334e5cf74a6/data/index.json
```

## Method

1. JavaScript in the browser tab of the Space downloaded `data/index.json` (branch `main`).
2. The script read the `models` list (365 entries). It made one CSV row from each entry.
3. The script copied the values from the fields in the table below. It did not calculate new values, except for the unit changes in step 4.
4. Unit changes:
   - Area scores (`*_skill`, `*_raw`): the source value (0 to 1) was multiplied by 100 and rounded to 1 decimal place. This matches the website.
   - `calibration_ece_pct`: the source `calibration.ece` was multiplied by 100 and rounded to 1 decimal place. This matches the "Calibration" column on the website.
   - All other numbers are as in the source.
5. Text values that contain a comma, a double quote or a line break are in double quotes, and inner double quotes are doubled (RFC 4180).
6. In the original export, empty cells mean that the source value was `null` or not present.
7. The rows were sorted by `public_only_score`, highest first.
8. Chrome saved the file to the Downloads folder.

## Original columns

| Column | Source field | Note |
|---|---|---|
| name | `name` | Display name |
| long_name | `long_name` | |
| variant | `variant` | |
| engine | `engine` | Internal identifier |
| base_model | `meta.base_model` | Empty for 14 models |
| technique | `meta.technique_name`, else `meta.technique` | For example, autoregressive |
| kind | `meta.kind` | |
| served_params | `meta.served_params` | Number of parameters |
| params_estimated | `meta.params_estimated` | true if the parameter count is an estimate |
| model_url | `meta.model_url` | |
| code_url | `meta.code_url` | |
| weights_repo | `meta.weights_repo` | |
| served_checkpoint | `meta.served_checkpoint` | |
| public_only_score | `scores.public_skill` | "Public only" score on the website |
| balanced_skill | `scores.balanced_skill` | |
| breadth_skill | `scores.breadth_skill` | |
| balanced_raw | `scores.balanced_raw` | |
| knowledge_skill … games_skill | `categories[id].skill` × 100 | Area columns on the website |
| knowledge_raw … games_raw | `categories[id].raw` × 100 | |
| calibration_ece_pct | `calibration.ece` × 100 | "Calibration" on the website |
| calibration_brier | `calibration.brier` | Fraction, 0 to 1 |
| calibration_acc | `calibration.acc` | Fraction, 0 to 1 |
| calibration_conf | `calibration.conf` | Fraction, 0 to 1 |
| latency_median_ms | `latency.median` | Milliseconds |
| latency_p95_ms | `latency.p95` | Milliseconds |
| latency_mean_ms | `latency.mean` | Milliseconds |
| coverage | `coverage` | Fraction of the benchmarks done |
| completed | `completed` | Number from the source. Its meaning is not documented. |

## Code

The code ran in four steps in the Chrome DevTools context of the Space page (https://huggingface.co/spaces/multimodalart/jev-decision-index), with top-level `await`. Below is the code as it ran, with line breaks added for reading.

### Step 1: Load the source file

```js
const d = await fetch('/spaces/multimodalart/jev-decision-index/resolve/main/data/index.json')
  .then(r => r.json());
window.__jev = d;
```

### Step 2: Build the CSV

```js
const d = window.__jev;
const cats = d.categories.map(c => c.id);   // knowledge, language, retrieval, tools, arts, games
const esc = v => {
  if (v === null || v === undefined) return '';
  const s = String(v);
  return /[",\n]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s;
};
const r2 = v => v == null ? null : Math.round(v * 1000) / 10;   // fraction -> percent, 1 decimal
const head = ['name','long_name','variant','engine','base_model','technique','kind',
  'served_params','params_estimated','model_url','code_url','weights_repo','served_checkpoint',
  'public_only_score','balanced_skill','breadth_skill','balanced_raw',
  ...cats.map(c => c + '_skill'), ...cats.map(c => c + '_raw'),
  'calibration_ece_pct','calibration_brier','calibration_acc','calibration_conf',
  'latency_median_ms','latency_p95_ms','latency_mean_ms','coverage','completed'];
const rows = d.models.map(m => {
  const mt = m.meta || {}, s = m.scores || {}, c = m.calibration || {}, l = m.latency || {};
  const cm = Object.fromEntries((m.categories || []).map(x => [x.id, x]));
  return [m.name, m.long_name, m.variant, m.engine, mt.base_model,
    mt.technique_name || mt.technique, mt.kind, mt.served_params, mt.params_estimated,
    mt.model_url, mt.code_url, mt.weights_repo, mt.served_checkpoint,
    s.public_skill, s.balanced_skill, s.breadth_skill, s.balanced_raw,
    ...cats.map(k => r2(cm[k]?.skill)), ...cats.map(k => r2(cm[k]?.raw)),
    c.ece == null ? null : Math.round(c.ece * 1000) / 10, c.brier, c.acc, c.conf,
    l.median, l.p95, l.mean, m.coverage,
    typeof m.completed === 'object' ? JSON.stringify(m.completed) : m.completed
  ].map(esc).join(',');
});
rows.sort();
window.__csv = [head.join(','), ...rows].join('\n');
```

### Step 3: Sort by Public only score

```js
const lines = window.__csv.split('\n');
const head = lines[0];
const body = lines.slice(1);
const idx = head.split(',').indexOf('public_only_score');
const parse = l => {   // minimal CSV line parser
  const out = []; let cur = '', q = false;
  for (const ch of l) {
    if (q) { if (ch == '"') q = false; else cur += ch; }
    else if (ch == '"') q = true;
    else if (ch == ',') { out.push(cur); cur = ''; }
    else cur += ch;
  }
  out.push(cur);
  return out;
};
body.sort((a, b) => (parseFloat(parse(b)[idx]) || -1) - (parseFloat(parse(a)[idx]) || -1));
window.__csv = [head, ...body].join('\n');
```

The same step also made a gzip copy of the CSV for a transfer test. That copy was not used and does not change the CSV.

### Step 4: Save the file

```js
const blob = new Blob([window.__csv], { type: 'text/csv' });
const a = document.createElement('a');
a.href = URL.createObjectURL(blob);
a.download = 'jev-decision-index-models.csv';
document.body.appendChild(a);
a.click();
a.remove();
```

### Hashes

The SHA-256 values above came from this code:

```js
const hx = async t => Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',
  typeof t === 'string' ? new TextEncoder().encode(t) : t)))
  .map(b => b.toString(16).padStart(2, '0')).join('');
const raw = await fetch('/spaces/multimodalart/jev-decision-index/resolve/main/data/index.json')
  .then(r => r.arrayBuffer());
await hx(window.__csv);   // CSV hash
await hx(raw);            // source file hash
```

To check the current CSV against the hash at the top, run `sha256sum jev-decision-index-models.csv` (Linux) or `shasum -a 256 jev-decision-index-models.csv` (macOS).

## Checks

- **Row count:** 365 data rows, the same as the number of entries in `models`.
- **Spot check against the website (2026-12-09):** for "Starlord 9B v2.1 Preview", the CSV and the "Full results" table agree: Public only 79.4, Knowledge 79.0, Language 74.3, Calibration 5.5, latency 27 ms.
- **Missing values:** all 365 rows have `public_only_score`. 14 rows have no `base_model`.

## Not included

These source fields are not in the CSV: per-benchmark results (`results`, `benchmarks`), `frozen_scores`, `counts`, `lifted`, `gaps`, `pending`, the calibration reliability bins, latency rows, `v03`, and the separate `jev` reference entry. Get them from the source file.

## Limits

- The website does not document all the fields. The column meanings come from the field names and from the spot check above.
- The data is a copy from the time stated above. The leaderboard can change.
- The source repository does not state a license for the data. Check with the Space owner before you publish the data again.
