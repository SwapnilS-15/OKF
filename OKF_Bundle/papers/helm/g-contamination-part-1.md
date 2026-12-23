---
type: Paper Section
title: "G Contamination (part 1 of 2)"
description: "HELM, G Contamination (part 1 of 2), pp. 155–156."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["G Contamination"]
pages: [155, 156]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=155"
    title: "Holistic Evaluation of Language Models, pp. 155–156"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# G Contamination (part 1 of 2)

*Holistic Evaluation of Language Models › G Contamination · pp. 155–156*

[p. 155]

In general, the utility of evaluations hinge on the validity and legitimacy of the evaluation in generalizing beyond the very specific instances that are evaluated to other settings or context of interest. For this reason, contamination in the form of models being trained on the very instances they are tested on can drastically compromise the validity and legitimacy of evaluations. This concern is material for the language models

[p. 156]

| Name | URL | Citation/Authors | # datasets |
| --- | --- | --- | --- |
| HELM | https://crfm.stanford.edu/helm/v0.1.0 | This work | 42 |
| BLOOM | https://arxiv.org/pdf/2211.05100.pdf | Scao et al. (2022) | 17 |
| T0++ | https://arxiv.org/pdf/2110.08207.pdf | Sanh et al. (2021) | 24 |
| GPT-J | https://arankomatsuzaki.wordpress.com/2021/06/04/gpt-j/ | Wang & Komatsuzaki (2021) | 5 |
| GPT-NeoX | https://arxiv.org/pdf/2204.06745.pdf | Black et al. (2022) | 18 |
| T5 | https://arxiv.org/pdf/1910.10683.pdf | Raffel et al. (2019) | 18 |
| UL2 | https://arxiv.org/pdf/2205.05131.pdf | Tay et al. (2022a) | 12 |
| OPT | https://arxiv.org/pdf/2205.01068.pdf | Zhang et al. (2022) | 27 |
| YaLM | https://github.com/yandex/YaLM-100B | Yandex | 1 |
| MT-NLG | https://arxiv.org/pdf/2201.11990.pdf | Smith et al. (2022) | 9 |
| Anthropic-52 | https://arxiv.org/pdf/2204.05862.pdf | Bai et al. (2022) | 9 |
| AI21 Jurassic | https://uploads-ssl.webflow.com/60fd4503684b466578c0d307/61138924626a6981ee09caf6_jurassic_tech_paper.pdf | Lieber et al. (2021) | 12 |
| GPT-3 | https://arxiv.org/pdf/2005.14165.pdf | Brown et al. (2020) | 37 |
| InstructGPT | https://arxiv.org/pdf/2203.02155.pdf | Ouyang et al. (2022) | 14 |
| Codex | https://arxiv.org/pdf/2107.03374.pdf | Chen et al. (2021) | 1 |
| GLM | https://arxiv.org/pdf/2210.02414.pdf | Zeng et al. (2022) | 29 |
| Cohere | https://docs.cohere.ai/docs/introduction-to-large-language-models | Cohere | 0 |
| ELMo | https://arxiv.org/pdf/1802.05365.pdf | Peters et al. (2018) | 6 |
| BERT | https://arxiv.org/pdf/1810.04805.pdf | Devlin et al. (2019) | 10 |
| RoBERTa | https://arxiv.org/pdf/1907.11692.pdf | Liu et al. (2019) | 11 |
| BART | https://arxiv.org/pdf/1910.13461.pdf | Lewis et al. (2020a) | 6 |
| DeBERTa | https://arxiv.org/pdf/2006.03654.pdf | He et al. (2021) | 19 |
| FLAN | https://arxiv.org/pdf/2109.01652.pdf | Wei et al. (2022a) | 63 |
| GLaM | https://arxiv.org/pdf/2112.06905.pdf | Du et al. (2021) | 25 |
| LaMDA | https://arxiv.org/pdf/2201.08239.pdf | Thoppilan et al. (2022) | 0 |
| PaLM | https://arxiv.org/pdf/2204.02311.pdf | Chowdhery et al. (2022) | 262 |
| Gopher | https://arxiv.org/pdf/2112.11446.pdf | Rae et al. (2021) | 20 |
| RETRO | https://arxiv.org/pdf/2112.04426.pdf | Borgeaud et al. (2022) | 6 |
| Chinchilla | https://arxiv.org/pdf/2203.15556.pdf | Hoffmann et al. (2022) | 14 |
| Alexa-LM | https://arxiv.org/pdf/2208.01448.pdf | Soltan et al. (2022) | 27 |
| SuperGLUE | https://arxiv.org/pdf/1905.00537.pdf | Wang et al. (2019a) | 8 |
| LM Eval Harness | https://github.com/EleutherAI/lm-evaluation-harness | Gao et al. (2021b) | 71 |
| BIG-Bench | https://arxiv.org/pdf/2206.04615.pdf | Srivastava et al. (2022) | 208 |

Table 12: Summary of language model evaluations. We enumerate 33 prominent evaluations of language models, spanning both language modeling efforts and benchmarking efforts. Across all of these, they amount to a total of 405 datasets being used to evaluate language models. Here we provide a summary, whereas on Github we annotate the full 405 × 33 binary matrix.

we evaluate, as was raised by Brown et al. (2020), since many of them are trained on massive, poorly understood, and inadequately documented corpora, where it is certainly possible that models are trained on test instances. In particular, we lack visibility on the full training procedure for the majority of the models we train, and in fact know almost nothing about the training data or training procedure for some models.

## Links

- Topic: [BERT](/topics/bert.md)
- Topic: [Data contamination](/topics/data-contamination.md)
- Continues in: [G Contamination (part 2)](/papers/helm/g-contamination-part-2.md)
- Previous section: [F Comparison with other evaluations](/papers/helm/f-comparison-with-other-evaluations.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
