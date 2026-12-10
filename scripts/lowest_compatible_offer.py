"""Rebuild the four GPU offer and cost columns for the December 6 Jev snapshot. See GPU_OFFERS.md."""

import csv
import sys
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from typing import NamedTuple

COLUMNS = (
    "lowest_compatible_offer_gpu",
    "lowest_compatible_offer_ram_gb",
    "hourly_cost_usd",
    "cost_per_1m_decisions_usd",
)
# Website defaults apply to every GPU, independently of measured single-request latency.
DECISIONS_PER_BUSY_SECOND = 10
BUSY_SHARE = Decimal("0.50")
DECISIONS_PER_PAID_HOUR = 3600 * DECISIONS_PER_BUSY_SECOND * BUSY_SHARE
RESERVE_PERCENT = 20
GB = 1_000_000_000


class Offer(NamedTuple):
    gpu: str
    gb: int
    cents_per_hour: int


# December 8–9 rates in the published self-hosted budget table.
OFFERS = (
    Offer("RTX A5000", 24, 27),
    Offer("A40", 48, 59),
    Offer("RTX 5090", 32, 139),
    Offer("A100 PCIe", 80, 209),
    Offer("H100 PCIe", 80, 289),
)
BLACKWELL = ("RTX 5090",)
HOPPER = ("H100 PCIe",)
NATIVE_FP8 = BLACKWELL + HOPPER


class Profile(NamedTuple):
    weight_gb: str
    allowed: tuple = ()
    minimum_gb: int = 0


# Decimal GB, permitted GPUs (empty means all), and any total memory floor.
# A runtime footprint used as an upper bound is documented with the sources.
PROFILES = {
    "d1-2b": Profile("3.84"),
    "span-02": Profile("16.4", BLACKWELL, 28),
    "blink-v0.3-26b-a4b-nvfp4": Profile("17.5", BLACKWELL),
    "decider-31b": Profile("31", BLACKWELL),
    "decider-35b-nvfp4": Profile("19.6", BLACKWELL),
    "nexus-smalldecision-26b-a4b": Profile("18.8", BLACKWELL),
    "razorback-one-read-3e296f08": Profile("18.9", BLACKWELL + HOPPER),
    "h2o-lightning-bolt-74b-v1.1": Profile("34.54", BLACKWELL),
    "winnow-12b-q8": Profile("12.67"),
    "winnow-e4b-q8": Profile("8.01"),
    "reflex-27b-pmscr": Profile("30.9", NATIVE_FP8),
    "jevfire-uncapped": Profile("30.9", NATIVE_FP8),
    "eikos-27b-fp8": Profile("31.2", NATIVE_FP8),
    "decider-2b-fp8-http": Profile("4.4", NATIVE_FP8),
    "cerno-27b-v1.1": Profile("29.4", NATIVE_FP8, 40),
    "cerno-31b-v1": Profile("34.9", NATIVE_FP8, 96),
    "deck31b": Profile("44", NATIVE_FP8, 80),
    "flexdm-gemma-4-31b": Profile("34.36", NATIVE_FP8, 76),
    "anyjev-l0-gemma-4-31b": Profile("62.55", NATIVE_FP8),
    "knowline-35b-a3b-gen1.5": Profile("35", NATIVE_FP8, 48),
    "logits-sigma-1-duo": Profile("61.1", NATIVE_FP8, 96),
    "jev-t5-342m-public-v2": Profile("1.369135108"),  # 342,283,777 × 4
}
NO_RENTAL = {
    "jev-1.13.0": "Hosted API only",
    "prumo": "No GPU required",
    "zev-latest": "No GPU required",
}


def lowest(weight_bytes, allowed=(), minimum_gb=0):
    candidates = (
        offer for offer in OFFERS
        if (not allowed or offer.gpu in allowed)
        and offer.gb >= minimum_gb
        and weight_bytes * 100 <= offer.gb * GB * (100 - RESERVE_PERCENT)
    )
    pick = min(candidates, key=lambda g: (g.cents_per_hour, -g.gb), default=None)
    if pick is None:
        return "No fit", "", "", ""
    hourly = Decimal(pick.cents_per_hour) / 100
    per_million = (hourly * 1_000_000 / DECISIONS_PER_PAID_HOUR).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )
    return pick.gpu, str(pick.gb), f"{hourly:.2f}", f"{per_million:.2f}"


def classify(row):
    engine = row["engine"]
    if engine in NO_RENTAL:
        return NO_RENTAL[engine], "", "", ""
    if engine in PROFILES:
        p = PROFILES[engine]
        return lowest(int(Decimal(p.weight_gb) * GB), p.allowed, p.minimum_gb)
    if not row["served_params"]:
        raise ValueError(f"Missing weight basis for {engine}")
    return lowest(int(row["served_params"]) * 2)


def rebuild(source, destination):
    reader = csv.DictReader(source)
    fields = [c for c in reader.fieldnames if c not in COLUMNS]
    writer = csv.DictWriter(destination, fieldnames=fields + list(COLUMNS), lineterminator="\n")
    writer.writeheader()
    for row in reader:
        row.update(zip(COLUMNS, classify(row)))
        writer.writerow(row)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 scripts/lowest_compatible_offer.py INPUT.csv > OUTPUT.csv")
    sys.stdout.reconfigure(encoding="utf-8", newline="")
    with Path(sys.argv[1]).open(encoding="utf-8", newline="") as source:
        rebuild(source, sys.stdout)
