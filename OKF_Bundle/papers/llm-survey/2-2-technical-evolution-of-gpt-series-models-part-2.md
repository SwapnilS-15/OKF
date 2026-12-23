---
type: Paper Section
title: "2.2 Technical Evolution of GPT-series Models (part 2 of 6)"
description: "LLM Survey, 2 OVERVIEW › 2.2 Technical Evolution of GPT-series Models (part 2 of 6), pp. 7–8."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["2 OVERVIEW", "2.2 Technical Evolution of GPT-series Models"]
pages: [7, 8]
part: [2, 6]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=7"
    title: "A Survey of Large Language Models, pp. 7–8"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 2.2 Technical Evolution of GPT-series Models (part 2 of 6)

*A Survey of Large Language Models › 2 OVERVIEW › 2.2 Technical Evolution of GPT-series Models · pp. 7–8*

[p. 7]

15. To better understand this sentence, we put some explanation

16. [https://lifearchitect.ai/ilya/](https://lifearchitect.ai/ilya/)

[p. 8]

TABLE 1: Statistics of large language models (having a size larger than 10B in this survey) in recent years, including the capacity evaluation, pre-training data scale (either in the number of tokens or storage size) and hardware resource costs. In this table, we only include LLMs with a public paper about the technical details. Here, “Release Time” indicates the date when the corresponding paper was officially released. “Publicly Available” means that the model checkpoints can be publicly accessible while “Closed Source” means the opposite. “Adaptation” indicates whether the model has been with subsequent fine-tuning: IT denotes instruction tuning and RLHF denotes reinforcement learning with human feedback. “Evaluation” indicates whether the model has been evaluated with corresponding abilities in their original paper: ICL denotes in-context learning and CoT denotes chain-of-thought. “\*” denotes the largest publicly available version.

| Model | Release Time | Size (B) | Base Model | Ad IT | aptation RLHF | Pre-train Data Scale | Latest Data Timestamp | Hardware (GPUs / TPUs) | Training Time | Eval ICL | uation CoT |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T5 [82] | Oct-2019 | 11 | - | - | - | 1T tokens | Apr-2019 | 1024 TPU v3 | - | ✓ | - |
| mT5 [83] | Oct-2020 | 13 | - | - | - | 1T tokens | - | - | - | ✓ | - |
| PanGu-α [84] | Apr-2021 | 13* | - | - | - | 1.1TB | - | 2048 Ascend 910 | - | ✓ | - |
| CPM-2 [85] | Jun-2021 | 198 | - | - | - | 2.6TB | - | - | - | - | - |
| T0 [28] | Oct-2021 | 11 | T5 | ✓ | - | - | - | 512 TPU v3 | 27 h | ✓ | - |
| CodeGen [86] | Mar-2022 | 16 | - | - | - | 577B tokens | - | - | - | ✓ | - |
| GPT-NeoX-20B [87] | Apr-2022 | 20 | - | - | - | 825GB | - | 96 40G A100 | - | ✓ | - |
| Tk-Instruct [88] | Apr-2022 | 11 | T5 | ✓ | - | - | - | 256 TPU v3 | 4 h | ✓ | - |
| UL2 [89] | May-2022 | 20 | - | - | - | 1T tokens | Apr-2019 | 512 TPU v4 | - | ✓ | ✓ |
| OPT [90] | May-2022 | 175 | - | - | - | 180B tokens | - | 992 80G A100 | - | ✓ | - |
| NLLB [91] | Jul-2022 | 54.5 | - | - | - | - | - | - | - | ✓ | - |
| CodeGeeX [92] | Sep-2022 | 13 | - | - | - | 850B tokens | - | 1536 Ascend 910 | 60 d | ✓ | - |
| GLM [93] | Oct-2022 | 130 | - | - | - | 400B tokens | - | 768 40G A100 | 60 d | ✓ | - |
| Flan-T5 [69] | Oct-2022 | 11 | T5 | ✓ | - | - | - | - | - | ✓ | ✓ |
| BLOOM [78] | Nov-2022 | 176 | - | - | - | 366B tokens | - | 384 80G A100 | 105 d | ✓ | - |
| mT0 [94] | Nov-2022 | 13 | mT5 | ✓ | - | - | - | - | - | ✓ | - |
| Galactica [35] | Nov-2022 | 120 | - | - | - | 106B tokens | - | - | - | ✓ | ✓ |
| BLOOMZ [94] | Nov-2022 | 176 | BLOOM | ✓ | - | - | - | - | - | ✓ | - |
| Publicly OPT-IML [95] | Dec-2022 | 175 | OPT | ✓ | - | - | - | 128 40G A100 | - | ✓ | ✓ |
| Available LLaMA [57] | Feb-2023 | 65 | - | - | - | 1.4T tokens | - | 2048 80G A100 | 21 d | ✓ | - |
| Pythia [96] | Apr-2023 | 12 | - | - | - | 300B tokens | - | 256 40G A100 | - | ✓ | - |
| CodeGen2 [97] | May-2023 | 16 | - | - | - | 400B tokens | - | - | - | ✓ | - |
| StarCoder [98] | May-2023 | 15.5 | - | - | - | 1T tokens | - | 512 40G A100 | - | ✓ | ✓ |
| LLaMA2 [99] | Jul-2023 | 70 | - | ✓ | ✓ | 2T tokens | - | 2000 80G A100 | - | ✓ | - |
| Baichuan2 [100] | Sep-2023 | 13 | - | ✓ | ✓ | 2.6T tokens | - | 1024 A800 | - | ✓ | - |
| QWEN [101] | Sep-2023 | 14 | - | ✓ | ✓ | 3T tokens | - | - | - | ✓ | - |
| FLM [102] | Sep-2023 | 101 | - | ✓ | - | 311B tokens | - | 192 A800 | 22 d | ✓ | - |
| Skywork [103] | Oct-2023 | 13 | - | - | - | 3.2T tokens | - | 512 80G A800 | - | ✓ | - |

## Links

- Previous part: [2.2 Technical Evolution of GPT-series Models (part 1)](/papers/llm-survey/2-2-technical-evolution-of-gpt-series-models-part-1.md)
- Continues in: [2.2 Technical Evolution of GPT-series Models (part 3)](/papers/llm-survey/2-2-technical-evolution-of-gpt-series-models-part-3.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
