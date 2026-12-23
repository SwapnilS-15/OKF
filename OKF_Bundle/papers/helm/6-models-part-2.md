---
type: Paper Section
title: "6 Models (part 2 of 3)"
description: "HELM, 6 Models (part 2 of 3), pp. 44–45."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["6 Models"]
pages: [44, 45]
part: [2, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=44"
    title: "Holistic Evaluation of Language Models, pp. 44–45"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 6 Models (part 2 of 3)

*Holistic Evaluation of Language Models › 6 Models · pp. 44–45*

[p. 44]

**Model selection.** As one of the pillars of this work, our aim was common understanding of language models. To achieve this ambition, we had to navigate the access conditions of different models (Liang et al., 2022). Some models were **open** (full model weights are available for download) (e.g. GPT-NeoX (20B), OPT (175B), BLOOM (176B)), some were **limited** API access (e.g. davinci (175B), J1-Jumbo v1 (178B), Cohere xlarge v20220609 (52.4B)), and some were **closed**, but the model owner provided us with access for this research effort (Anthropic-LM v4-s3 (52B), TNLG v2 (530B)). Unfortunately, we did not evaluate models that we could not access (e.g. Google’s PaLM (Chowdhery et al., 2022) and LaMDA (Thoppilan et al., 2022), DeepMind’s Gopher (Rae et al., 2021) and RETRO (Borgeaud et al., 2022)). We more extensively discuss missing models in §10.4: missing-models. We encourage future work to evaluate these models to allow for common understanding, and to develop standards for research access to these models (Liang et al., 2022).

| Model | Hardware |
| --- | --- |
| GPT-J (6B) | 2×A100 (10.4%); 4×2080 Ti (89.6%) |
| GPT-NeoX (20B) | 2×A100 (73.9%); 11×2080 Ti (26.1%) |
| T5 (11B) | 2×A100 (59.1%); 8×2080 Ti (40.9%) |
| T0++ (11B) | 2×A100 (1.1%); 8×2080 Ti (98.9%) |
| UL2 (20B) | 2×A100 (3.5%); 16×2080 Ti (96.5%) |
| YaLM (100B) | 8×A100 |
| GLM (130B) | 8×A100 |
| OPT (66B) | 8×A100 |
| OPT (175B) | 8×A100 |
| BLOOM (176B) | 8×A100 |

Table 6: Hardware and compute for public models. To perform inference on the public models, we used the Together Research Computer. At the time of this work, Together Research Computer connects clusters at several institutions. We mainly use NVIDIA GeForce RTX 2080 Ti GPUs and NVIDIA A100 GPUs to perform inference. If jobs were run on multiple hardware configurations, we report all configurations separated by “;” (with the percentage of GPU hours spent on each configuration).

**Computational Resources.** For models that required we provide computational resources, we used the Together Research Computer (Table 6).58 Specifically, Together Research Computer employs pipeline parallelism to achieve high-throughput inference: the model is partitioned across GPUs and the GPUs communicate with each other the activations of the model to accomplish forward passes to get the predictions. Generally, Together Research Computer will dispatch inference jobs to idle GPUs. For models hosted via commercial APIs, the providers of these models graciously provided us sufficient API credits to evaluate their models as part of this effort.

**Live systems.** For both the private models and commercial APIs, we are evaluating live systems that may be regularly updated in some cases. Unfortunately, the practices of (publicly disclosed) version control and the corresponding change logs are uneven across model providers. For this reason, to the extent available, we report model versions (e.g. the version date for Cohere models).

The results we produce are specific to the model versions at the time we queried them: we record these timestamps in the results we release. Further, due the scale of our evaluation, it is possible that models change over the duration of our evaluation, but we assume they do not change. To the extent the models/APIs change, we anticipate the change is fairly gradual, therefore the results are not subject to large shocks, but we encourage efforts to longitudinally monitor such changes to clarify their nature (cf. Chen et al., 2022). Similarly, we note that the models we evaluate may be deprecated at some point after our evaluation.

58Together Research Computer: [https://together.xyz](https://together.xyz)

59This may relate to observations of unexpected non-determinism in model behavior as reported in [https://twitter.com/OfirPress/status/1542610741668093952](https://twitter.com/OfirPress/status/1542610741668093952) and studied in Ruis et al. (2022).

[p. 45]

**Isolated technical issues.** In general, we evaluate every model on every scenario (see Figure 4), and for every scenario we measure every metric (see Table 4). However, in a few isolated cases, we encounter issues/concerns that are generally attributable to specific model providers. We believe these issues are quite marginal in influencing the overall results (e.g. most models are not affected at all, and even affected models are affected on few scenarios).

## Links

- Previous part: [6 Models (part 1)](/papers/helm/6-models-part-1.md)
- Continues in: [6 Models (part 3)](/papers/helm/6-models-part-3.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
