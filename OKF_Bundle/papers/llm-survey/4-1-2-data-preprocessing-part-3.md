---
type: Paper Section
title: "4.1.2 Data Preprocessing (part 3 of 3)"
description: "LLM Survey, 4 PRE-TRAINING › 4.1 Data Collection and Preparation › 4.1.2 Data Preprocessing (part 3 of 3), pp. 19–20."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["4 PRE-TRAINING", "4.1 Data Collection and Preparation", "4.1.2 Data Preprocessing"]
pages: [19, 20]
part: [3, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=19"
    title: "A Survey of Large Language Models, pp. 19–20"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.1.2 Data Preprocessing (part 3 of 3)

*A Survey of Large Language Models › 4 PRE-TRAINING › 4.1 Data Collection and Preparation › 4.1.2 Data Preprocessing · pp. 19–20*

[p. 19]

Although it is expedient to leverage an existing tokenizer (e.g., OPT [90] and GPT-3 [55] utilize the tokenizer of GPT-2 [26]), using a tokenizer specially designed for the pre-training corpus can be highly beneficial [78], especially for the corpus that consists of diverse domains, languages, and formats. Therefore, recent LLMs often train the customized tokenizers specially for the pre-training corpus with the SentencePiece library [245], which includes Byte-level BPE and Unigram tokenization. A note is that normalization techniques in BPE, such as NFKC [246], may degrade the tokenization performance [34, 64, 78]. When extending exist-

22. https://huggingface.co/learn/nlp-course/chapter6

[p. 20]

Data        Data Mixture
Source
Stage 1
Stage 2        Stage
Stage
···
Data Curriculum

Fig. 8: An illustration of data scheduling for pre-training LLMs.

ing LLMs (i.e., continual pre-training or instruction tuning), we should be also aware of the potential side effect with customized tokenizers. For example, LLaMA trains the BPE tokenizer based on a pre-training corpus mainly consisting of English texts, and the derived vocabulary might be less capable in processing non-English data, e.g., taking longer inference latency to generate Chinese texts.

**Discussion on Effect of Data Quality.** For pre-training, the quality of pre-training data is vital to the model capacities of LLMs. Existing work has shown that pre-training on the low-quality corpus, such as noisy, toxic, and duplicate data, would largely hurt the performance of models [64, 234, 236, 238]. Recent studies, such as T5 [82], GLaM [112], and Gopher [64], have investigated the influence of data quality on the LLMs’ capacities. By comparing the performance of models trained on the filtered and unfiltered corpus, they have reached the similar conclusion that pre-training LLMs on cleaned data can improve the model performance. More specifically, the duplication of data may result in “double descent” (referring to the phenomenon of performance initially deteriorating and subsequently improving) [234, 247], or even overwhelm the training process [234]. In addition, it has been shown that duplicate data degrades the ability of LLMs to copy from the context, which might further affect the generalization capacity of LLMs using in-context learning [234]. Therefore, as suggested in [56, 64, 78, 227], it is essential to utilize preprocessing methods like quality filtering, toxic filtering and deduplication to carefully clean the pre-training corpus (as illustrated in Section 4.1.2), to improve stability of the training process and avoid affecting the model performance.

## Links

- Previous part: [4.1.2 Data Preprocessing (part 2)](/papers/llm-survey/4-1-2-data-preprocessing-part-2.md)
- Next section: [4.1.3 Data Scheduling](/papers/llm-survey/4-1-3-data-scheduling-part-1.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
