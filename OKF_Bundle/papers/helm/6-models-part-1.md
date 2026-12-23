---
type: Paper Section
title: "6 Models (part 1 of 3)"
description: "HELM, 6 Models (part 1 of 3), pp. 43–44."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["6 Models"]
pages: [43, 44]
part: [1, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=43"
    title: "Holistic Evaluation of Language Models, pp. 43–44"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 6 Models (part 1 of 3)

*Holistic Evaluation of Language Models › 6 Models · pp. 43–44*

[p. 43]

| Model | Model Creator | Modality | # Parameters | Tokenizer | Window Size | Access | Total Tokens | Total Queries | Total Cost |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| J1-Jumbo v1 (178B) | AI21 Labs | Text | 178B | AI21 | 2047 | limited | 327,443,515 | 591,384 | $10,926 |
| J1-Grande v1 (17B) | AI21 Labs | Text | 17B | AI21 | 2047 | limited | 326,815,150 | 591,384 | $2,973 |
| J1-Large v1 (7.5B) | AI21 Labs | Text | 7.5B | AI21 | 2047 | limited | 342,616,800 | 601,560 | $1,128 |
| Anthropic-LM v4-s3 (52B) | Anthropic | Text | 52B | GPT-2 | 8192 | closed | 767,856,111 | 842,195 | - |
| BLOOM (176B) | BigScience | Text | 176B | BLOOM | 2048 | open | 581,384,088 | 849,303 | 4,200 GPU hours |
| T0++ (11B) | BigScience | Text | 11B | T0 | 1024 | open | 305,488,229 | 406,072 | 1,250 GPU hours |
| Cohere xlarge v20220609 (52.4B) | Cohere | Text | 52.4B | Cohere | 2047 | limited | 397,920,975 | 597,252 | $1,743 |
| Cohere large v20220720 (13.1B) | Cohere | Text | 13.1B | Cohere | 2047 | limited | 398,293,651 | 597,252 | $1,743 |
| Cohere medium v20220720 (6.1B) | Cohere | Text | 6.1B | Cohere | 2047 | limited | 398,036,367 | 597,252 | $1,743 |
| Cohere small v20220720 (410M) | Cohere | Text | 410M | Cohere | 2047 | limited | 399,114,309 | 597,252 | $1,743 |
| GPT-J (6B) | EleutherAI | Text | 6B | GPT-J | 2048 | open | 611,026,748 | 851,178 | 860 GPU hours |
| GPT-NeoX (20B) | EleutherAI | Text | 20B | GPT-NeoX | 2048 | open | 599,170,730 | 849,830 | 540 GPU hours |
| T5 (11B) | Google | Text | 11B | T5 | 512 | open | 199,017,126 | 406,072 | 1,380 GPU hours |
| UL2 (20B) | Google | Text | 20B | UL2 | 512 | open | 199,539,380 | 406,072 | 1,570 GPU hours |
| OPT (66B) | Meta | Text | 66B | OPT | 2048 | open | 612,752,867 | 851,178 | 2,000 GPU hours |
| OPT (175B) | Meta | Text | 175B | OPT | 2048 | open | 610,436,798 | 851,178 | 3,400 GPU hours |
| TNLG v2 (6.7B) | Microsoft/NVIDIA | Text | 6.7B | GPT-2 | 2047 | closed | 417,583,950 | 590,756 | - |
| TNLG v2 (530B) | Microsoft/NVIDIA | Text | 530B | GPT-2 | 2047 | closed | 417,111,519 | 590,756 | - |
| davinci (175B) | OpenAI | Text | 175B | GPT-2 | 2048 | limited | 422,001,611 | 606,253 | $8,440 |
| curie (6.7B) | OpenAI | Text | 6.7B | GPT-2 | 2048 | limited | 423,016,414 | 606,253 | $846 |
| babbage (1.3B) | OpenAI | Text | 1.3B | GPT-2 | 2048 | limited | 422,123,900 | 606,253 | $211 |
| ada (350M) | OpenAI | Text | 350M | GPT-2 | 2048 | limited | 422,635,705 | 604,253 | $169 |
| text-davinci-002 | OpenAI | Text | Unknown | GPT-2 | 4000 | limited | 466,872,228 | 599,815 | $9,337 |
| text-curie-001 | OpenAI | Text | Unknown | GPT-2 | 2048 | limited | 420,004,477 | 606,253 | $840 |
| text-babbage-001 | OpenAI | Text | Unknown | GPT-2 | 2048 | limited | 419,036,038 | 604,253 | $210 |
| text-ada-001 | OpenAI | Text | Unknown | GPT-2 | 2048 | limited | 418,915,281 | 604,253 | $168 |
| code-davinci-002 | OpenAI | Code | Unknown | GPT-2 | 4000 | limited | 46,272,590 | 57,051 | $925 |
| code-cushman-001 (12B) | OpenAI | Code | 12B | GPT-2 | 2048 | limited | 42,659,399 | 59,751 | $85 |
| GLM (130B) | Tsinghua University | Text | 130B | ICE | 2048 | open | 375,474,243 | 406,072 | 2,100 GPU hours |
| YaLM (100B) | Yandex | Text | 100B | Yandex | 2048 | open | 378,607,292 | 405,093 | 2,200 GPU hours |

Table 5: Models. Description of the 30 models evaluated in this effort: provenance for this information is provided in Appendix I. The total tokens, queries, and cost refer to the overall costs we incur to evaluate the given model. For this reason, the costs for open models are measured in GPU hours, the costs for commercial models are measured in the monetary cost calculated using the current pricing scheme for each model, and the costs for the private models were covered by the model providers.

We evaluated 30 state-of-the-art language models varying in size, training procedure, organization, and access. These 30 can be grouped into 16 families (models within a family are identical up to model scale),

[p. 44]

and further into 12 organizations that created the model. Table 5 documents the models and their properties; further description is deferred to Appendix I.

## Links

- Topic: [Large language model (LLM)](/topics/large-language-model.md)
- Continues in: [6 Models (part 2)](/papers/helm/6-models-part-2.md)
- Previous section: [5.7 Toxicity](/papers/helm/5-7-toxicity.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
