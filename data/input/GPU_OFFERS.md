# Lowest compatible GPU offer

The [CSV](jev-decision-index-models.csv) gives a single-GPU rental estimate for each decision model. Of 365 entries, 347 have an offer, 15 have no fit at the default reserve, two run without a GPU by default and one is available only as a hosted API.

- `lowest_compatible_offer_gpu` gives the selected GPU or a status.
- `lowest_compatible_offer_ram_gb` gives the GPU’s advertised VRAM in decimal GB. It is empty for status rows. A value of 80 means the selected card has 80 GB. Model weights, peak GPU memory and host RAM are separate quantities.
- `hourly_cost_usd` gives the site's hourly rental rate for the selected GPU.
- `cost_per_1m_decisions_usd` gives the estimated rental cost per million successful decisions. Both cost fields are numeric USD values with two decimal places. They stay empty when the page has no applicable GPU price.

## How the website selects an offer

The [self-hosted budget page](https://dasheffie.github.io/decision-model-presentations/#self-hosted-budget) displays `g.name` and `g.gb` in [openCosts](https://github.com/dasheffie/decision-model-presentations/blob/3507945791ee792d622c32eacff1cdd9685fddde/index.html#L782-L793). The [published JavaScript](https://github.com/dasheffie/decision-model-presentations/blob/3507945791ee792d622c32eacff1cdd9685fddde/index.html#L506-L540) supplies the offers and compatibility checks. [screenedOffer](https://github.com/dasheffie/decision-model-presentations/blob/3507945791ee792d622c32eacff1cdd9685fddde/index.html#L761-L765) picks the winner.

1. Use the published weight size when available for the selected configuration. The default estimate is `served_params × 2 / 1,000,000,000` GB for BF16. Include all resident parameters, including inactive experts. The 11 counts flagged by `params_estimated` remain estimates.
2. Check hardware requirements, including any minimum total memory. Reserve 20% of advertised VRAM for the runtime, activations and cache. Keep the offer if the weight size is at most 80% of VRAM. Compare before display rounding.
3. Select the lowest hourly rate. At equal rates, prefer more VRAM. Use the page’s December 8–9, 2026 rates without a user override. The shortlist GPU, throughput, utilization, ranking and license status do not select this cell.

| GPU | VRAM (GB) | Weight limit (GB) | USD/hour | USD per 1M decisions | Rows |
|---|---:|---:|---:|---:|---:|
| RTX A5000 | 24 | 19.2 | 0.27 | 15.00 | 215 |
| A40 | 48 | 38.4 | 0.59 | 32.78 | 24 |
| RTX 5090 | 32 | 25.6 | 1.39 | 77.22 | 6 |
| A100 PCIe | 80 | 64 | 2.09 | 116.11 | 94 |
| H100 PCIe | 80 | 64 | 2.89 | 160.56 | 8 |

For example, Clef Flash has 19.30 GB of weights. The RTX A5000 allows 19.2 GB, so it fails. Both the A40 and RTX 5090 have enough memory. The A40 costs less. Span-02 needs Blackwell hardware, so it gets the RTX 5090 even though its weights occupy just 16.4 GB.

## How the website calculates costs

[The table](https://github.com/dasheffie/decision-model-presentations/blob/3507945791ee792d622c32eacff1cdd9685fddde/index.html#L782-L793) assumes 10 successful decisions per second while busy and 50% utilization for every model. Those defaults yield 3,600 × 10 × 0.50 = 18,000 decisions per paid GPU-hour. The [cost formula](https://github.com/dasheffie/decision-model-presentations/blob/3507945791ee792d622c32eacff1cdd9685fddde/index.html#L530) is `hourly_cost_usd × 1,000,000 / 18,000`, rounded to cents at the end.

For example, Clef Flash on the A40 costs $0.59 per hour. At the default throughput, that gives $32.78 per million decisions. All models assigned the same GPU have the same estimated costs. The calculation excludes license fees and other operating expenses. Replace the throughput and utilization assumptions with measurements before budgeting for a deployment.

## How the screen extends to this snapshot

The deployed page stores the weight and hardware inputs for 23 open checkpoints. The [rebuild script](../../scripts/lowest_compatible_offer.py) applies the same selection rule to the December 6 leaderboard. It uses the full BF16 calculation for 340 rows, the 22 profiles below for specific releases, and three statuses that need no rental. The table lists source links for the inputs. The page itself supplies the d1-2B and Span-02 profiles. The other 20 profiles are extensions for this CSV.

For FP8 configurations below, assume native FP8 weights and activations on the RTX 5090 or H100. The [vLLM precision guide](https://docs.vllm.ai/en/latest/features/quantization/fp8/) distinguishes this from weight-only execution on older GPUs. For Blackwell-only releases the RTX 5090 is the only listed candidate. See the [NVIDIA GPU table](https://developer.nvidia.com/cuda-gpus). No optional lower-precision conversion, CPU offload, multiple GPUs or custom rental price is assumed. A GPU used for a benchmark alone does not establish a hardware requirement.

| Engine | Weight input or upper bound (GB) | Basis and additional constraints |
|---|---:|---|
| `d1-2b` | 3.84 | [Liquid AI checkpoint](https://huggingface.co/LiquidAI/d1-2B/tree/main) as recorded on the page. |
| `span-02` | 16.4 | [Span-02](https://huggingface.co/respanai/span-02) uses mixed NVFP4/FP8. The page requires a Blackwell RTX 5090 with at least 28 GB total. |
| `blink-v0.3-26b-a4b-nvfp4` | 17.5 | [Blink NVFP4](https://huggingface.co/PixilabAI/Blink-v0.3-26B-A4B-NVFP4) targets Blackwell. |
| `decider-31b` | 31 | [Mapika](https://huggingface.co/Mapika/decider-31b) requires Blackwell. The 5090 allows only 25.6 GB for weights. |
| `decider-35b-nvfp4` | 19.6 | [Mapika NVFP4](https://huggingface.co/Mapika/decider-35b-a3b-nvfp4) targets Blackwell. |
| `nexus-smalldecision-26b-a4b` | 18.8 | [Nexus](https://huggingface.co/nexus-syntegra/Nexus-SmallDecision-26B-A4B-v2.0-SystemOne-Jev) retains the [NVIDIA NVFP4 layout](https://huggingface.co/nvidia/Gemma-4-26B-A4B-NVFP4/tree/main). Blackwell. |
| `razorback-one-read-3e296f08` | 18.9 | [Served package](https://huggingface.co/nvidia/diffusiongemma-26B-A4B-it-NVFP4/tree/main) and [NVIDIA support](https://huggingface.co/nvidia/diffusiongemma-26B-A4B-it-NVFP4) for Blackwell or Hopper. |
| `h2o-lightning-bolt-74b-v1.1` | 34.54 | Sum of seven rounded [file sizes](https://huggingface.co/h2oai/h2o-lightning-bolt-74b/tree/main). The [published backend](https://huggingface.co/h2oai/h2o-lightning-bolt-74b) uses Blackwell kernels. |
| `winnow-12b-q8` | 12.67 | [Q8_0 text file](https://huggingface.co/EldanRing/Winnow-12B), excluding the optional vision projector. |
| `winnow-e4b-q8` | 8.01 | [Q8_0 text file](https://huggingface.co/EldanRing/Winnow-E4B/blob/main/docs/QUICKSTART.md). |
| `reflex-27b-pmscr`, `jevfire-uncapped` | 30.9 each | [Qwen3.8-27B-FP8](https://huggingface.co/Qwen/Qwen3.8-27B-FP8/tree/main) from the recorded base or served checkpoint. Native FP8. |
| `eikos-27b-fp8` | 31.2 | [Eikos build comparison](https://huggingface.co/caiovicentino1/Eikos-27B) and [FP8 package](https://huggingface.co/caiovicentino1/Eikos-27B-FP8). Native FP8. |
| `decider-2b-fp8-http` | ≤4.4 | [Text and vision weights](https://huggingface.co/Mapika/decider-2b) give a conservative upper bound. Use the CSV’s [FP8 serving mode](https://github.com/Mapika/decider/blob/main/docs/SERVING.md). |
| `cerno-27b-v1.1`, `cerno-31b-v1` | 29.4 and 34.9 | [27B](https://radar-huggingface.686f6c61.dev/en/models/apertixai-cerno-27b-v1-1) and [31B](https://radar-huggingface.686f6c61.dev/en/models/apertixai-cerno-31b-v1) FP8 size estimates. Use the [author’s serving guidance](https://github.com/apertixsk/cerno-inference) of 40 and 96 GB total, respectively. |
| `deck31b` | ≤44 | [Server](https://github.com/krishna-gogineni-765/deck31b) requires native FP8 and at least 80 GB. Steady-state GPU usage bounds the resident weights. |
| `flexdm-gemma-4-31b` | 34.36 | [FlexDM](https://github.com/1000luca/FlexDM) reports about 32 GiB of FP8 weights and checks for 72,000 MiB free at startup. Round the minimum up to 76 decimal GB. |
| `anyjev-l0-gemma-4-31b` | ≤62.55 | [AnyJev](https://github.com/MorrisZJ/anyjev-l0-gemma) converts weights to FP8 at load. The BF16 size bounds the resident weights. Native FP8. |
| `knowline-35b-a3b-gen1.5` | 35 | [KnowLine](https://huggingface.co/PelaAI/KnowLine-35B-A3B-Gen1.5) serves FP8 at load and recommends at least 48 GB. |
| `logits-sigma-1-duo` | 61.1 | [Two FP8 checkpoints](https://huggingface.co/logitshq/Logits-Sigma-1-Duo) total 33.3 + 27.8 GB. The published configuration needs about 96 GB. |
| `jev-t5-342m-public-v2` | 1.369 | The [publisher](https://huggingface.co/Elfsong/jev-flan-t5-large-20261017-public-v2) supplies 342,283,777 parameters stored in FP32. The source count in the CSV remains blank. |

## Rows without an offer

| GPU field | Rows | Interpretation |
|---|---:|---|
| No fit | 15 | No single listed offer passes the memory and hardware checks. Different reserves, runtimes or cards could change the result. |
| No GPU required | 2 | [Prumo](https://huggingface.co/tardellirs/prumo) uses CPU rules. [Zev](https://github.com/bhubbard/zev-rs) uses no neural weights by default. |
| Hosted API only | 1 | [Jev 1.13](https://docs.typesafe.ai/models) has no public self-hosted checkpoint. |

## Verification and limits

The published page was rendered with all origins visible and default rental settings. The calculation reproduced the offers and both cost fields for all 23 open checkpoints, including the two Hopper-only Nemotron Diffusion servers. Neither server is in this CSV. Matching exact model URLs, release URLs or versioned engine IDs yielded 17 common entries. All 17 results agreed, including Drex v2.0’s `No fit`.

Treat the remaining entries as estimates. The screen does not prove that the software will run on the card, that commercial use is allowed or that a specific workload will fit. Check actual peak memory, startup requirements, runtime support, price and availability before renting.

From the repository root, run these commands to reproduce the CSV with Python 3.9 or later. The script accepts the 51-, 53- or 55-column file and writes to standard output.

```sh
python3 scripts/lowest_compatible_offer.py data/input/jev-decision-index-models.csv > /tmp/jev-offers.csv
cmp /tmp/jev-offers.csv data/input/jev-decision-index-models.csv
```
