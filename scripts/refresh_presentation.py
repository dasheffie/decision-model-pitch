"""Rebuild the data block of index.html from the CSV and the matching Jev release."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
SOURCE = "https://huggingface.co/spaces/multimodalart/jev-decision-index"
REV = "344ca60cb325e76ebcf7014e4347e334e5cf74a6"
DIGESTS = {
    "v03.json": "221788115fd9fed932757bade29582aa010044d31dbcd27235873dbdebe29070",
    "own.json": "82da73bc58fdd586671ee8bc1dc338bb1da0eab2b236334ce346dd309e5d81e4",
}
AREAS = ("knowledge", "language", "retrieval", "tools", "arts")
NUMBERS = ("hourly_cost_usd", "lowest_compatible_offer_ram_gb", "cost_per_1m_decisions_usd",
           "balanced_skill", "public_only_score", "calibration_ece_pct", "latency_median_ms",
           "coverage", *(k + "_skill" for k in AREAS))
TEXT = ("engine", "name", "base_model", "base_model_lab", "base_model_country",
        "model_url", "code_url", "base_model_country_source_url", "base_model_obligations",
        "lowest_compatible_offer_gpu", *(model + "_model_" + field
        for model in ("decision", "base") for field in ("license", "license_source_url",
        "commercial_terms", "commercial_terms_category")))


def source(name, folder):
    if folder:
        data = (folder / name).read_bytes()
    else:
        with urlopen(f"{SOURCE}/raw/{REV}/data/{name}", timeout=60) as resp:
            data = resp.read()
    if hashlib.sha256(data).hexdigest() != DIGESTS[name]:
        raise ValueError(f"Unexpected snapshot for {name}")
    return json.loads(data)


def private_scores(areas, scale, score):
    # Jev index.html, privAreaS / privOverviewCard. Public-only CSV area
    # scores and games_skill cannot supply the six private spokes.
    result = []
    for key in AREAS:
        _, _, numerator, denominator = areas[key]
        z = (numerator / denominator - scale["mS"]) / scale["sS"]
        result.append(round(max(0, scale["mB"] + scale["sB"] * z), 5))
    return result + [score["eq"]["O"]]


def build(folder):
    scores = {m["engine"]: m for m in source("v03.json", folder)["models"]}
    own = source("own.json", folder)
    areas = {m["e"]: m["a"] for m in own["models"]}
    with (ROOT / "data/input/jev-decision-index-models.csv").open(encoding="utf8", newline="") as f:
        rows = list(csv.DictReader(f))
    engines = {r["engine"] for r in rows}
    if len(engines) != len(rows) or engines != scores.keys() - {"jev"} or engines != areas.keys() - {"jev"}:
        raise ValueError("Expected one CSV entry per index engine, excluding Jev itself")
    strings = {}
    values = []
    for row in rows:
        engine = row["engine"]
        score = scores[engine]
        if (float(row["balanced_skill"]) != score["v"] or
                float(row["public_only_score"]) != score["pub"] or
                abs(score["v"] - .6 * score["eq"]["S"] - .4 * score["eq"]["O"]) > .011):
            raise ValueError(f"Inconsistent scores for {engine}")
        if any(v and not v.startswith("https://") for k, v in row.items() if k.endswith("_url")):
            raise ValueError(f"Unexpected link for {engine}")
        names = [strings.setdefault(row[k], len(strings)) for k in TEXT]
        numbers = [float(row[k]) if row[k] else None for k in NUMBERS]
        values.append(names + numbers + [score["eq"]["S"], private_scores(areas[engine], own["eq"], score)])
    return dict(strings=list(strings), fields=TEXT + NUMBERS + ("same", "spokes"),
                textCount=len(TEXT), rows=values)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-dir", type=Path, help="Use local v03.json and own.json")
    args = parser.parse_args()
    data = build(args.source_dir)
    html = ROOT / "index.html"
    marker = '<script id="models" type="application/json">'
    before, after = html.read_text(encoding="utf8").split(marker)
    _, end = after.split("</script>", 1)
    payload = json.dumps(data, ensure_ascii=False, allow_nan=False, separators=(",", ":"))
    html.write_text(before + marker + payload.replace("<", r"\u003c") + "</script>" + end, encoding="utf8")
    print(f"Embedded {len(data['rows'])} models in {html.name}")
