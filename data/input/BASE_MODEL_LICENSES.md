# Base model licenses and commercial terms

The [CSV](jev-decision-index-models.csv) covers 365 leaderboard entries. All 85 distinct names in `base_model` have a license and two sources. For the 14 missing names, see [entries without a recorded base](#entries-without-a-recorded-base). Sources checked on 2026-12-09.

**Scope.** The four license fields describe the base weights. A leaderboard fine-tune, a hosted API, training data, software and optional dependencies can each have different terms. Check the exact release before deployment. The summaries highlight commercial use and redistribution conditions. The linked agreements govern.

## Commercial terms categories

The field `base_model_commercial_terms_category` groups the 21 distinct summaries in `base_model_commercial_terms`. Each of the 365 leaderboard rows counts once, including repeated bases and the three rows with no weight license. Percentages use all 365 rows and are rounded to two decimal places.

| Category | Rows | Share | Meaning |
|---|---:|---:|---|
| No commercial restrictions | 321 | 87.95% | The reviewed license permits commercial use without a commercial fee, revenue cap or separate approval. Standard license conditions apply. |
| No commercial restrictions (component notices) | 20 | 5.48% | The same commercial permissions apply. An included component has its own license and notice requirements. |
| Commercial use not allowed | 9 | 2.47% | The published license excludes commercial use. Separate permission would be needed. |
| Revenue threshold | 6 | 1.64% | The summary ties a paid commercial license to annual revenue. |
| Review needed | 5 | 1.37% | The summary flags a specific uncertainty about the parent, component terms, bundled notices or training data. |
| No fixed weights | 2 | 0.55% | The engine has no learned weights or selects an optional model at runtime. |
| Use-case restrictions | 1 | 0.27% | Commercial use is subject to a policy that excludes specific applications. |
| Hosted API | 1 | 0.27% | The provider offers paid API access. No public license for the underlying weights was identified. |
| **Total** | **365** | **100.00%** | |

**No commercial restrictions** describes the right to use the base weights commercially. Across both categories, 341 rows (93.42%) have no identified license condition specific to commercial use. Copying, modifying or distributing the weights can still carry obligations. Read the adjacent terms and linked agreement for each release.

### Component notices

For 20 rows, the model includes material covered by a second license. The extra conditions apply to the included material. They do not add commercial fees or revenue limits.

| Component license | Rows | Models and components | Required notices |
|---|---:|---|---|
| [MIT](https://opensource.org/license/mit) | 17 | The [Ettin rerankers](https://huggingface.co/blog/ettin-reranker) use [Ettin encoders](https://huggingface.co/jhu-clsp/ettin-encoder-150m) (16 rows). [GLiNER2](https://huggingface.co/fastino/gliner2-large-v1/blob/f66477f556414d6d478a2e10e3685c3b4a167475/config.json) uses [DeBERTa](https://huggingface.co/microsoft/deberta-v3-large) (one row). | Keep the copyright and permission notices with copies or substantial portions. |
| [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0.html) | 3 | [MiMo](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B) uses [Qwen3.5](https://huggingface.co/Qwen/Qwen3.5-9B). [UltraVBERT](https://huggingface.co/athrael-soju/UltraVBERT) includes UltraBERT and SigLIP2. [Nemotron Bolt E4B](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16) uses Gemma 4. | When redistributing, include the license, mark modified files and retain applicable notices, including relevant NOTICE attributions. |

### Classification rules

1. For rows without a base license, use **Hosted API** for Jev 1.13 and **No fixed weights** for Prumo and Zev.
2. Use **Commercial use not allowed** for Crivo (five CC-BY-NC-4.0 rows), MobileMoE (three FAIR rows) and EXAONE (one row). Their permitted noncommercial activities differ. The original terms retain these distinctions.
3. Use **Revenue threshold** for LFM and **Use-case restrictions** for Gemma Terms of Use. Both allow some commercial use.
4. Use **Review needed** when a specific issue remains unresolved. The five entries are Copernicus (component notices), Logits Sigma-1 Duo and Mapika Decider (training data), SingVL (exact parent) and GLiFormer (backbone terms).
5. For the remaining rows, use **No commercial restrictions (component notices)** if the summary identifies an additional MIT or Apache-2.0 obligation for an included component. Otherwise use **No commercial restrictions**.

## Commercial terms by license

Counts are leaderboard rows, including repeated bases. The three empty license cells have a reason in `base_model_commercial_terms`.

| License | Rows | What to check |
|---|---:|---|
| [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0.html) | 331 | Royalty-free commercial use. Distribute the license, mark modified files and retain applicable notices, including relevant NOTICE content. |
| [MIT](https://opensource.org/license/mit) | 12 | Commercial use allowed. Include copyright and permission notices in copies or substantial portions. |
| [LFM Open License v1.0](https://www.liquid.ai/lfm-license) | 6 | Commercial use is free below $10 million in annual revenue. Above that, obtain a paid license. See the boundary case below. |
| [CC-BY-NC-4.0](https://creativecommons.org/licenses/by-nc/4.0/legalcode.en) | 5 | Crivo weights allow noncommercial use with attribution. Commercial use requires separate permission. The [code license](https://github.com/tardellirs/crivo-decision-encoders#license) is Apache-2.0. |
| [FAIR Noncommercial Research License](https://huggingface.co/facebook/MobileMoE-S-Base/blob/main/LICENSE) | 3 | MobileMoE restricts the model, results and outputs to noncommercial research. The acceptable use policy also applies. |
| [OpenMDW-1.1](https://github.com/OpenMDW/OpenMDW/blob/main/1.1/LICENSE.OpenMDW-1.1) | 2 | Royalty-free commercial use. Preserve the agreement and applicable copyright and origin notices on distribution. |
| [EXAONE AI Model License Agreement 1.2 - NC](https://huggingface.co/LGAI-EXAONE/EXAONE-4.0-1.2B/blob/main/LICENSE) | 1 | Research and education only. LG requires a separate commercial agreement. Section 3.1 also bars use of the model, derivatives or outputs to develop competing models. |
| [Gemma Terms of Use](https://gemma.ai/resources/terms/) | 1 | Gemma 3 270M permits commercial use subject to the [use policy](https://gemma.ai/resources/prohibited-use/), which prohibits automated decisions affecting rights or well-being. Hosting counts as distribution. Pass on the agreement, enforce restrictions and mark changes. Other distributions also require a Notice file. |
| Apache-2.0 AND MIT | 1 | Copernicus combines components with separate obligations. See the evidence below. |
| Empty | 3 | The base is undisclosed, absent or selectable at runtime. |

**Liquid AI at exactly $10 million.** The [license](https://huggingface.co/LiquidAI/LFM2.5-2.6B-Base/blob/main/LICENSE) defines the threshold inclusively in section 1. Section 5 uses an exceedance test. The [pricing page](https://www.liquid.ai/pricing) describes revenue below and above that amount. Confirm the exact boundary with Liquid AI. The commercial restriction applies to derivatives too. When distributing, include the license, retain applicable notices and identify changes.

## Named bases

Match the first column to the exact `base_model` value. A confirming source can cover the same checkpoint, its family or the applicable commercial terms. Some are separate documents from the same publisher. The primary source in each row is the CSV link.

| Base model | Rows | License | Primary source | Confirmation |
|---|---:|---|---|---|
| `answerdotai/ModernBERT-base` | 1 | Apache-2.0 | [Model card](https://huggingface.co/answerdotai/ModernBERT-base) | [Kodiak license inventory](https://github.com/grizzlypeaksoftware/kodiak/blob/main/data/LICENSES.md) |
| `answerdotai/ModernBERT-large` | 4 | Apache-2.0 | [Model card](https://huggingface.co/answerdotai/ModernBERT-large) | [Kodiak license inventory](https://github.com/grizzlypeaksoftware/kodiak/blob/main/data/LICENSES.md) |
| `athrael-soju/UltraVBERT` | 1 | MIT | [Model card](https://huggingface.co/athrael-soju/UltraVBERT) | [recentmodel.com](https://recentmodel.com/models/athrael-soju/UltraVBERT/) |
| `cross-encoder/ettin-reranker-150m-v1` | 6 | Apache-2.0 | [Model card](https://huggingface.co/cross-encoder/ettin-reranker-150m-v1) | [AI Modeling](https://www.aimodeling.com/en/news/slug/ettin-reranker-6-sizes-17m-1b-apache2) |
| `cross-encoder/ettin-reranker-17m-v1` | 2 | Apache-2.0 | [Model card](https://huggingface.co/cross-encoder/ettin-reranker-17m-v1) | [AI Modeling](https://www.aimodeling.com/en/news/slug/ettin-reranker-6-sizes-17m-1b-apache2) |
| `cross-encoder/ettin-reranker-1b-v1` | 1 | Apache-2.0 | [Model card](https://huggingface.co/cross-encoder/ettin-reranker-1b-v1) | [AI Modeling](https://www.aimodeling.com/en/news/slug/ettin-reranker-6-sizes-17m-1b-apache2) |
| `cross-encoder/ettin-reranker-32m-v1` | 2 | Apache-2.0 | [Model card](https://huggingface.co/cross-encoder/ettin-reranker-32m-v1) | [AI Modeling](https://www.aimodeling.com/en/news/slug/ettin-reranker-6-sizes-17m-1b-apache2) |
| `cross-encoder/ettin-reranker-400m-v1` | 2 | Apache-2.0 | [Model card](https://huggingface.co/cross-encoder/ettin-reranker-400m-v1) | [AI Modeling](https://www.aimodeling.com/en/news/slug/ettin-reranker-6-sizes-17m-1b-apache2) |
| `cross-encoder/ettin-reranker-68m-v1` | 3 | Apache-2.0 | [Model card](https://huggingface.co/cross-encoder/ettin-reranker-68m-v1) | [AI Modeling](https://www.aimodeling.com/en/news/slug/ettin-reranker-6-sizes-17m-1b-apache2) |
| `dmis-lab/UltraBERT-150M` | 1 | Apache-2.0 | [Model card](https://huggingface.co/dmis-lab/UltraBERT-150M) | [ailookout.news](https://ailookout.news/blog/ultrabert-dmis-lab-32k-encoder-classification-retrieval-apache/) |
| `dmis-lab/UltraBERT-380M` | 2 | Apache-2.0 | [Model card](https://huggingface.co/dmis-lab/UltraBERT-380M) | [ailookout.news](https://ailookout.news/blog/ultrabert-dmis-lab-32k-encoder-classification-retrieval-apache/) |
| `facebook/MobileMoE-L-Base` | 1 | FAIR Noncommercial Research License | [License file](https://huggingface.co/facebook/MobileMoE-L-Base/blob/main/LICENSE) | [Publisher card](https://huggingface.co/facebook/MobileMoE-L-Base) |
| `facebook/MobileMoE-M-Base` | 1 | FAIR Noncommercial Research License | [License file](https://huggingface.co/facebook/MobileMoE-M-Base/blob/main/LICENSE) | [Publisher card](https://huggingface.co/facebook/MobileMoE-M-Base) |
| `facebook/MobileMoE-S-Base` | 1 | FAIR Noncommercial Research License | [License file](https://huggingface.co/facebook/MobileMoE-S-Base/blob/main/LICENSE) | [Publisher card](https://huggingface.co/facebook/MobileMoE-S-Base) |
| `fastino/gliner2-large-v1` | 1 | Apache-2.0 | [Model card](https://huggingface.co/fastino/gliner2-large-v1) | [metatext.ai](https://metatext.ai/system-one/models/gliner2-large-v1) |
| `FINAL-Bench/Darwin-27B-RSI` | 1 | Apache-2.0 | [Model card](https://huggingface.co/FINAL-Bench/Darwin-27B-RSI/blob/main/README.md) | [HF Radar](https://radar-huggingface.686f6c61.dev/en/models/final-bench-darwin-27b-rsi) |
| `google/diffusiongemma-26B-A4B-it` | 4 | Apache-2.0 | [Model card](https://huggingface.co/google/diffusiongemma-26B-A4B-it) | [Google documentation](https://gemma.ai/models/diffusiongemma/) |
| `google/embeddinggemma-2` | 1 | Apache-2.0 | [Model card](https://huggingface.co/google/embeddinggemma-2) | [Google developer guide](https://developers.googleblog.com/en/embeddinggemma-2-the-developer-guide/) |
| `google/flan-t5-large` | 1 | Apache-2.0 | [Model card](https://huggingface.co/google/flan-t5-large) | [AWS model catalog](https://docs.aws.amazon.com/sagemaker/latest/dg/jumpstart-foundation-models-latest.html) |
| `google/gemma-3-270m` | 1 | Gemma Terms of Use | [Gemma terms](https://gemma.ai/resources/terms/) | [Publisher card](https://huggingface.co/google/gemma-3-270m) |
| `google/gemma-4-12B` | 2 | Apache-2.0 | [Model card](https://huggingface.co/google/gemma-4-12B) | [Google documentation](https://gemma.ai/models/gemma-4/model-card/) |
| `google/gemma-4-12B-it` | 7 | Apache-2.0 | [Model card](https://huggingface.co/google/gemma-4-12B-it) | [Google documentation](https://gemma.ai/models/gemma-4/model-card/) |
| `google/gemma-4-26B-A4B-it` | 12 | Apache-2.0 | [Model card](https://huggingface.co/google/gemma-4-26B-A4B-it) | [Google documentation](https://gemma.ai/models/gemma-4/model-card/) |
| `google/gemma-4-31B` | 1 | Apache-2.0 | [Model card](https://huggingface.co/google/gemma-4-31B) | [Google documentation](https://gemma.ai/models/gemma-4/model-card/) |
| `google/gemma-4-31B-it` | 38 | Apache-2.0 | [Model card](https://huggingface.co/google/gemma-4-31B-it) | [Google documentation](https://gemma.ai/models/gemma-4/model-card/) |
| `google/gemma-4-E2B-it` | 4 | Apache-2.0 | [Model card](https://huggingface.co/google/gemma-4-E2B-it) | [Google documentation](https://gemma.ai/models/gemma-4/model-card/) |
| `google/gemma-4-E4B` | 1 | Apache-2.0 | [Model card](https://huggingface.co/google/gemma-4-E4B) | [Google documentation](https://gemma.ai/models/gemma-4/model-card/) |
| `google/gemma-4-E4B-it` | 7 | Apache-2.0 | [Model card](https://huggingface.co/google/gemma-4-E4B-it) | [Google documentation](https://gemma.ai/models/gemma-4/model-card/) |
| `IFM/K2-Horizon-3.7B` | 1 | Apache-2.0 | [Model card](https://huggingface.co/IFM/K2-Horizon-3.7B) | [IFM release](https://ifm.ai/k2/press-release/) |
| `jhu-clsp/ettin-encoder-17m` | 1 | MIT | [Model card](https://huggingface.co/jhu-clsp/ettin-encoder-17m) | [Kodiak license inventory](https://github.com/grizzlypeaksoftware/kodiak/blob/main/data/LICENSES.md) |
| `jhu-clsp/ettin-encoder-1b` | 1 | MIT | [Model card](https://huggingface.co/jhu-clsp/ettin-encoder-1b) | [Kodiak license inventory](https://github.com/grizzlypeaksoftware/kodiak/blob/main/data/LICENSES.md) |
| `jhu-clsp/ettin-encoder-400m` | 3 | MIT | [Model card](https://huggingface.co/jhu-clsp/ettin-encoder-400m) | [Kodiak license inventory](https://github.com/grizzlypeaksoftware/kodiak/blob/main/data/LICENSES.md) |
| `jhu-clsp/ettin-encoder-68m` | 2 | MIT | [Model card](https://huggingface.co/jhu-clsp/ettin-encoder-68m) | [Kodiak license inventory](https://github.com/grizzlypeaksoftware/kodiak/blob/main/data/LICENSES.md) |
| `jhu-clsp/mmBERT-small` | 1 | MIT | [Model card](https://huggingface.co/jhu-clsp/mmBERT-small) | [Dakia notices](https://github.com/DakiaMail/dakia-desktop/blob/main/THIRD_PARTY_NOTICES.md) |
| `knowledgator/gliclass-modern-base-v2.0` | 1 | Apache-2.0 | [Model card](https://huggingface.co/knowledgator/gliclass-modern-base-v2.0) | [socket.dev](https://socket.dev/huggingface/package/knowledgator/gliclass-modern-base-v2.0?type=model) |
| `knowledgator/gliformer-large-v1` | 1 | Apache-2.0 | [Model card](https://huggingface.co/knowledgator/gliformer-large-v1) | [writeble.com](https://writeble.com/2026/09/17/knowledgator-opens-gliformer-apache-2-0-schema-conditioned-extraction-encoder/) |
| `kshitijthakkar/loggenix-moe-0.4B-0.2A-sft-s4` | 1 | Apache-2.0 | [Model card](https://huggingface.co/kshitijthakkar/loggenix-moe-0.4B-0.2A-sft-s4) | [friendli.ai](https://friendli.ai/models/kshitijthakkar/loggenix-moe-0.4B-0.2A-sft-s4) |
| `LGAI-EXAONE/EXAONE-4.0-1.2B` | 1 | EXAONE AI Model License Agreement 1.2 - NC | [License file](https://huggingface.co/LGAI-EXAONE/EXAONE-4.0-1.2B/blob/main/LICENSE) | [LG technical report](https://www.lgresearch.ai/data/cdn/upload/EXAONE_4_0.pdf#page=15) |
| `LiquidAI/LFM2.5-2.6B-Base` | 1 | LFM Open License v1.0 | [License file](https://huggingface.co/LiquidAI/LFM2.5-2.6B-Base/blob/main/LICENSE) | [Liquid AI pricing](https://www.liquid.ai/pricing) |
| `LiquidAI/LFM2.5-Encoder-350M` | 1 | LFM Open License v1.0 | [License file](https://huggingface.co/LiquidAI/LFM2.5-Encoder-350M/blob/main/LICENSE) | [Liquid AI pricing](https://www.liquid.ai/pricing) |
| `LiquidAI/LFM2.5-VL-3B` | 1 | LFM Open License v1.0 | [License file](https://huggingface.co/LiquidAI/LFM2.5-VL-3B/blob/main/LICENSE) | [Liquid AI pricing](https://www.liquid.ai/pricing) |
| `LiquidAI/LFM3-Omni-2B` | 1 | LFM Open License v1.0 | [License file](https://huggingface.co/LiquidAI/LFM3-Omni-2B/blob/main/LICENSE) | [Liquid AI pricing](https://www.liquid.ai/pricing) |
| `LiquidAI/LFM3-VL-2B` | 1 | LFM Open License v1.0 | [License file](https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/LICENSE) | [Liquid AI pricing](https://www.liquid.ai/pricing) |
| `Lukitaduarte/dinah-0-apache` | 1 | Apache-2.0 | [Model card](https://huggingface.co/Lukitaduarte/dinah-0-apache) | [Publisher card](https://huggingface.co/Lukitaduarte/dinah-0) |
| `Mapika/decider-2b` | 1 | Apache-2.0 | [Model card](https://huggingface.co/Mapika/decider-2b) | [decisioneval.dev](https://decisioneval.dev/models/decider-2b/) |
| `microsoft/deberta-v3-large` | 2 | MIT | [Model card](https://huggingface.co/microsoft/deberta-v3-large) | [ACL Anthology](https://aclanthology.org/2026.findings-acl.440.pdf#page=18) |
| `mistralai/Ministral-3-8B-Base-2512` | 1 | Apache-2.0 | [Model card](https://huggingface.co/mistralai/Ministral-3-8B-Base-2512) | [Mistral documentation](https://docs.mistral.ai/models/model-cards/ministral-3-8b-25-12) |
| `nvidia/Gemma-4-26B-A4B-NVFP4` | 1 | Apache-2.0 | [Model card](https://huggingface.co/nvidia/Gemma-4-26B-A4B-NVFP4) | [Google documentation](https://gemma.ai/resources/apache-2/) |
| `nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB` | 1 | OpenMDW-1.1 | [Model card](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB) | [OpenModelWeights](https://openmodelweights.com/models/nvidia-nvidia-nemotron-3-5-bolt-74b-a9b-24gb/) |
| `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16` | 1 | OpenMDW-1.1 | [Model card](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16) | [NVIDIA NIM](https://build.nvidia.com/nvidia/nemotron-3.5-bolt-e4b/modelcard) |
| `openbmb/MiniCPM5-2B` | 1 | Apache-2.0 | [Model card](https://huggingface.co/openbmb/MiniCPM5-2B) | [FreeWeights](https://freeweights.allternit.com/alt.freeweights.minicpm/openbmb/MiniCPM5-2B/) |
| `perplexity-ai/pplx-decider-flash-v1.3` | 1 | Apache-2.0 | [Model card](https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3) | [FlexAI](https://flex.ai/models/pplx-decider-flash-v1-3) |
| `Qwen/Qwen2.5-1.5B` | 1 | Apache-2.0 | [License file](https://huggingface.co/Qwen/Qwen2.5-1.5B/blob/main/LICENSE) | [Ollama](https://ollama.com/library/qwen2.5:1.5b) |
| `Qwen/Qwen3-0.6B-Base` | 2 | Apache-2.0 | [License file](https://huggingface.co/Qwen/Qwen3-0.6B-Base/blob/main/LICENSE) | [VentureBeat](https://venturebeat.com/business/alibaba-launches-open-source-qwen3-model-that-surpasses-openai-o1-and-deepseek-r1) |
| `Qwen/Qwen3-1.7B-Base` | 1 | Apache-2.0 | [License file](https://huggingface.co/Qwen/Qwen3-1.7B-Base/blob/main/LICENSE) | [VentureBeat](https://venturebeat.com/business/alibaba-launches-open-source-qwen3-model-that-surpasses-openai-o1-and-deepseek-r1) |
| `Qwen/Qwen3-4B` | 2 | Apache-2.0 | [License file](https://huggingface.co/Qwen/Qwen3-4B/blob/main/LICENSE) | [VentureBeat](https://venturebeat.com/business/alibaba-launches-open-source-qwen3-model-that-surpasses-openai-o1-and-deepseek-r1) |
| `Qwen/Qwen3-4B-Instruct-2507` | 2 | Apache-2.0 | [License file](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE) | [VentureBeat](https://venturebeat.com/business/alibaba-launches-open-source-qwen3-model-that-surpasses-openai-o1-and-deepseek-r1) |
| `Qwen/Qwen3-8B-Base` | 1 | Apache-2.0 | [Model card](https://huggingface.co/Qwen/Qwen3-8B-Base) | [VentureBeat](https://venturebeat.com/business/alibaba-launches-open-source-qwen3-model-that-surpasses-openai-o1-and-deepseek-r1) |
| `Qwen/Qwen3-Omni-30B-A3B-Instruct` | 1 | Apache-2.0 | [Model card](https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct) | [Computerworld](https://www.computerworld.com/article/4061578/new-alibaba-model-qwen3-omni-heightens-competition-in-multimodal-ai.html) |
| `Qwen/Qwen3.5-0.8B` | 21 | Apache-2.0 | [License file](https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE) | [MATS Research](https://github.com/MATSResearch/compute_wiki/blob/master/docs/models-and-compute/open-weights-models.md) |
| `Qwen/Qwen3.5-0.8B-Base` | 6 | Apache-2.0 | [License file](https://huggingface.co/Qwen/Qwen3.5-0.8B-Base/blob/main/LICENSE) | [MATS Research](https://github.com/MATSResearch/compute_wiki/blob/master/docs/models-and-compute/open-weights-models.md) |
| `Qwen/Qwen3.5-27B` | 3 | Apache-2.0 | [License file](https://huggingface.co/Qwen/Qwen3.5-27B/blob/main/LICENSE) | [MATS Research](https://github.com/MATSResearch/compute_wiki/blob/master/docs/models-and-compute/open-weights-models.md) |
| `Qwen/Qwen3.5-2B` | 16 | Apache-2.0 | [License file](https://huggingface.co/Qwen/Qwen3.5-2B/blob/main/LICENSE) | [MATS Research](https://github.com/MATSResearch/compute_wiki/blob/master/docs/models-and-compute/open-weights-models.md) |
| `Qwen/Qwen3.5-2B-Base` | 3 | Apache-2.0 | [License file](https://huggingface.co/Qwen/Qwen3.5-2B-Base/blob/main/LICENSE) | [MATS Research](https://github.com/MATSResearch/compute_wiki/blob/master/docs/models-and-compute/open-weights-models.md) |
| `Qwen/Qwen3.5-35B-A3B` | 3 | Apache-2.0 | [License file](https://huggingface.co/Qwen/Qwen3.5-35B-A3B/blob/main/LICENSE) | [MATS Research](https://github.com/MATSResearch/compute_wiki/blob/master/docs/models-and-compute/open-weights-models.md) |
| `Qwen/Qwen3.5-35B-A3B-Base` | 1 | Apache-2.0 | [License file](https://huggingface.co/Qwen/Qwen3.5-35B-A3B-Base/blob/main/LICENSE) | [MATS Research](https://github.com/MATSResearch/compute_wiki/blob/master/docs/models-and-compute/open-weights-models.md) |
| `Qwen/Qwen3.5-4B` | 44 | Apache-2.0 | [License file](https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE) | [MATS Research](https://github.com/MATSResearch/compute_wiki/blob/master/docs/models-and-compute/open-weights-models.md) |
| `Qwen/Qwen3.5-4B-Base` | 15 | Apache-2.0 | [License file](https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE) | [MATS Research](https://github.com/MATSResearch/compute_wiki/blob/master/docs/models-and-compute/open-weights-models.md) |
| `Qwen/Qwen3.5-9B` | 27 | Apache-2.0 | [License file](https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE) | [MATS Research](https://github.com/MATSResearch/compute_wiki/blob/master/docs/models-and-compute/open-weights-models.md) |
| `Qwen/Qwen3.5-9B-Base` | 4 | Apache-2.0 | [License file](https://huggingface.co/Qwen/Qwen3.5-9B-Base/blob/main/LICENSE) | [MATS Research](https://github.com/MATSResearch/compute_wiki/blob/master/docs/models-and-compute/open-weights-models.md) |
| `Qwen/Qwen3.6-27B` | 1 | Apache-2.0 | [License file](https://huggingface.co/Qwen/Qwen3.6-27B/blob/main/LICENSE) | [MATS Research](https://github.com/MATSResearch/compute_wiki/blob/master/docs/models-and-compute/open-weights-models.md) |
| `Qwen/Qwen3.6-35B-A3B` | 5 | Apache-2.0 | [License file](https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE) | [MATS Research](https://github.com/MATSResearch/compute_wiki/blob/master/docs/models-and-compute/open-weights-models.md) |
| `Qwen/Qwen3.8-27B` | 42 | Apache-2.0 | [License file](https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE) | [MATS Research](https://github.com/MATSResearch/compute_wiki/blob/master/docs/models-and-compute/open-weights-models.md) |
| `Qwen/Qwen3.8-27B-FP8` | 1 | Apache-2.0 | [License file](https://huggingface.co/Qwen/Qwen3.8-27B-FP8/blob/main/LICENSE) | [MATS Research](https://github.com/MATSResearch/compute_wiki/blob/master/docs/models-and-compute/open-weights-models.md) |
| `StandardThinking/StandardOne-3B` | 1 | Apache-2.0 | [Model card](https://huggingface.co/StandardThinking/StandardOne-3B) | [Standard Thinking](https://standardthinking.ai/docs/standard-one/) |
| `StandardThinking/StandardOne-8B` | 1 | Apache-2.0 | [Model card](https://huggingface.co/StandardThinking/StandardOne-8B) | [Standard Thinking](https://standardthinking.ai/docs/standard-one/) |
| `tardellirs/crivo-17m` | 1 | CC-BY-NC-4.0 | [Model card](https://huggingface.co/tardellirs/crivo-17m) | [Crivo paper](https://arxiv.org/html/2610.30970v1) |
| `tardellirs/crivo-1b` | 1 | CC-BY-NC-4.0 | [Model card](https://huggingface.co/tardellirs/crivo-1b) | [Crivo paper](https://arxiv.org/html/2610.30970v1) |
| `tardellirs/crivo-32m` | 1 | CC-BY-NC-4.0 | [Model card](https://huggingface.co/tardellirs/crivo-32m) | [Crivo paper](https://arxiv.org/html/2610.30970v1) |
| `tardellirs/crivo-400m` | 1 | CC-BY-NC-4.0 | [Model card](https://huggingface.co/tardellirs/crivo-400m) | [Crivo paper](https://arxiv.org/html/2610.30970v1) |
| `tardellirs/crivo-68m` | 1 | CC-BY-NC-4.0 | [Model card](https://huggingface.co/tardellirs/crivo-68m) | [Crivo paper](https://arxiv.org/html/2610.30970v1) |
| `vllm-sr/d3` | 2 | Apache-2.0 | [License file](https://huggingface.co/vllm-sr/d3/blob/main/LICENSE) | [Publisher card](https://huggingface.co/vllm-sr/d3) |
| `vllm-sr/d3-flash` | 1 | Apache-2.0 | [License file](https://huggingface.co/vllm-sr/d3-flash/blob/main/LICENSE) | [Publisher card](https://huggingface.co/vllm-sr/d3-flash) |
| `vllm-sr/d3-ultra` | 1 | Apache-2.0 | [License file](https://huggingface.co/vllm-sr/d3-ultra/blob/main/LICENSE) | [Publisher card](https://huggingface.co/vllm-sr/d3-ultra) |
| `XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B` | 1 | MIT | [Model card](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B) | [Anchor Terminal](https://www.anchorterminal.com/tools/mimo-v2-6-distill-qwen-9b) |

## Entries without a recorded base

Match by `engine`. The [origin research](BASE_MODEL_ORIGINS.md#rows-with-no-recorded-base-model) documents how the publishers identify each base. The CSV retains the original empty `base_model` cells. Seven releases identify a checkpoint, one identifies a family and three combine multiple models. The other three entries have no identifiable fixed base license.

| Engine | Basis | License | Primary source | Confirmation |
|---|---|---|---|---|
| `reax-1.4` | Three component models | Apache-2.0 | [Attribution](https://huggingface.co/decisionmodels/REAX-1.4/blob/main/ATTRIBUTION.md) | [Publisher card](https://huggingface.co/decisionmodels/REAX-1.4) |
| `copernicus-57b-fla` | Gemma and Qwen merges | Apache-2.0 AND MIT | [Model card](https://huggingface.co/Poindexter-Labs/Copernicus-57B) | [AIDb](https://theaidatabase.com/m/poindexter-labs-copernicus-57b.html) |
| `logits-sigma-1-duo` | KnowLine-31B-Gen1 and d3-ultra | Apache-2.0 | [Model card](https://huggingface.co/logitshq/Logits-Sigma-1-Duo) | [decisionmodels.ai](https://decisionmodels.ai/models/logits-sigma) |
| `singvl-4b-v2` | Qwen3.5 family only | Apache-2.0 | [Model card](https://huggingface.co/inclusionAI/SingVL_S1_4B) | [MATS Research](https://github.com/MATSResearch/compute_wiki/blob/master/docs/models-and-compute/open-weights-models.md) |
| `gs1-9b` | Qwen/Qwen3.5-9B | Apache-2.0 | [License file](https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE) | [MATS Research](https://github.com/MATSResearch/compute_wiki/blob/master/docs/models-and-compute/open-weights-models.md) |
| `gs1-4b` | Qwen/Qwen3.5-4B | Apache-2.0 | [License file](https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE) | [MATS Research](https://github.com/MATSResearch/compute_wiki/blob/master/docs/models-and-compute/open-weights-models.md) |
| `gs1-2b` | Qwen/Qwen3.5-2B | Apache-2.0 | [License file](https://huggingface.co/Qwen/Qwen3.5-2B/blob/main/LICENSE) | [MATS Research](https://github.com/MATSResearch/compute_wiki/blob/master/docs/models-and-compute/open-weights-models.md) |
| `jev-1.13.0` | Undisclosed base | — | [Agreement](https://typesafe.ai/legal/mca) | [typesafe.ai](https://typesafe.ai/pricing) |
| `gs1-0.8b` | Qwen/Qwen3.5-0.8B | Apache-2.0 | [License file](https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE) | [MATS Research](https://github.com/MATSResearch/compute_wiki/blob/master/docs/models-and-compute/open-weights-models.md) |
| `meta-encoder-v1` | meta-models/Muse-Glimmer-30B | Apache-2.0 | [License file](https://huggingface.co/meta-models/Muse-Glimmer-30B/blob/main/LICENSE) | [Publisher card](https://huggingface.co/meta-models/Muse-Glimmer-30B) |
| `prumo` | No trained weights | — | [Model card](https://huggingface.co/tardellirs/prumo) | [Prumo code](https://github.com/tardellirs/prumo) |
| `laya-1e28ac20` | answerdotai/ModernBERT-large | Apache-2.0 | [Model card](https://huggingface.co/answerdotai/ModernBERT-large) | [Kodiak license inventory](https://github.com/grizzlypeaksoftware/kodiak/blob/main/data/LICENSES.md) |
| `zev-latest` | No fixed checkpoint | — | [Zev code](https://github.com/bhubbard/zev-rs) | [code.brandonhubbard.com](https://code.brandonhubbard.com/zev-rs/) |
| `lfm350-sdpa` | LiquidAI/LFM2.5-350M | LFM Open License v1.0 | [License file](https://huggingface.co/LiquidAI/LFM2.5-350M/blob/main/LICENSE) | [Liquid AI pricing](https://www.liquid.ai/pricing) |

### Component and release checks

- **Copernicus.** [Poindexter Labs](https://www.poindexterlabs.ai/blog/building-decision-models) lists Copernicus-31B, [KnowLine 1.5](https://huggingface.co/PelaAI/KnowLine-31B-Gen1.5), sn92-gen-p5 and [d3-ultra](https://huggingface.co/vllm-sr/d3-ultra). The 57B release declares Apache-2.0. [Another release using sn92-gen-p5](https://huggingface.co/decisionmodels/REAX-1.3) identifies that component as MIT. The combined field flags both obligations. Verify the original component revision and bundled notices before redistribution.
- **SingVL.** Its publisher names the Qwen3.5 family. [The family inventory](https://github.com/MATSResearch/compute_wiki/blob/master/docs/models-and-compute/open-weights-models.md) lists Apache-2.0 for the published Qwen3.5 sizes. The exact parent remains unspecified. This does not establish a license for SingVL’s own weights.
- **Training data.** [Mapika](https://huggingface.co/Mapika/decider-2b) and [Logits](https://huggingface.co/logitshq/Logits-Sigma-1-Duo) list restrictions on some training sources. The CSV reports the declared weight license and flags the need for review. [Dinah-0 Apache](https://huggingface.co/Lukitaduarte/dinah-0-apache) is a separate release that excludes the noncommercial sources identified in the original Dinah-0 card.
- **GLiFormer.** The [checkpoint](https://huggingface.co/knowledgator/gliformer-large-v1) declares Apache-2.0. The separate license for the underlying `knowledgator/DeBERTa-large-joint-3000` backbone could not be confirmed. See the [model documentation](https://docs.knowledgator.com/docs/frameworks/gliformer/pretrained-models/).
