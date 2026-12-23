---
type: Paper Section
title: "3.2 Commonly Used Corpora for Pre-training (part 2 of 2)"
description: "LLM Survey, 3 RESOURCES OF LLMS › 3.2 Commonly Used Corpora for Pre-training (part 2 of 2), p. 14."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["3 RESOURCES OF LLMS", "3.2 Commonly Used Corpora for Pre-training"]
pages: [14, 14]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=14"
    title: "A Survey of Large Language Models, p. 14"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 3.2 Commonly Used Corpora for Pre-training (part 2 of 2)

*A Survey of Large Language Models › 3 RESOURCES OF LLMS › 3.2 Commonly Used Corpora for Pre-training · p. 14*

[p. 14]

**Wikipedia.** Wikipedia [164] is an online encyclopedia containing a large volume of high-quality articles on diverse topics. Most of these articles are composed in an expository style of writing (with supporting references), covering a wide range of languages and fields. Typically, the Englishonly filtered versions of Wikipedia are widely used in most LLMs (e.g., GPT-3 [55], LaMDA [68], and LLaMA [57]). Wikipedia is available in multiple languages, so it can be used in multilingual settings.

**Code.** To collect code data, existing work mainly crawls open-source licensed codes from the Internet. Two major sources are public code repositories under open-source licenses (e.g., GitHub) and code-related question-answering platforms (e.g., StackOverflow). Google has publicly released the BigQuery dataset [165], which includes a substantial number of open-source licensed code snippets in various programming languages, serving as a representative code dataset. CodeGen has utilized BIGQUERY [86], a subset of the BigQuery dataset, for training the multilingual version of CodeGen (CodeGen-Multi). In addition, Hugging Face has collected and released a code dataset named The Stack [175], covering more than 30 programming languages. The Stack is continuously updated, and the v1.2 version has expanded to 358 programming languages. Based on this dataset, BigCode further processed it and released StarCoder [98], which is also the pre-training data of the model StarCoder.

**Mixed Data.** In addition to the aforementioned specific types of datasets, different types of data have been combined to facilitate usage by researchers. The Pile [166] is a large-scale, diverse, and open-source text dataset consisting of over 800GB of data from multiple sources, including books, websites, codes, scientific papers, and social media platforms. It is constructed from 22 diverse high-quality subsets. The Pile dataset is widely used in models with different parameter scales, such as GPT-J (6B) [176], Code-Gen (16B) [86], and Megatron-Turing NLG (530B) [113]. ROOTS [167] is composed of various smaller datasets (totally 1.61 TB of text) and covers 59 different languages (containing natural languages and programming languages), which have been used for training BLOOM [78]. Another mixture dataset is Dolma [177], which includes web text from Common Crawl, academic papers from Semantic Scholar, GitHub code, books, social media from Reddit, and Wikipedia data. Dolma consisting of 3T tokens of approximately 200TB of raw text and has been used to train OLMo [178].

In practice, it commonly requires a mixture of different data sources for pre-training LLMs (see Figure 6), instead of a single corpus. Therefore, existing studies commonly mix several ready-made datasets (e.g., C4, OpenWebText, and the Pile), and then perform further processing to obtain the pre-training corpus. Furthermore, to train the LLMs that are adaptive to specific applications, it is also important to extract data from relevant sources (e.g., Wikipedia and BigQuery) for enriching the corresponding information in

pre-training data.

TABLE 3: A detailed list of available collections for instruction tuning.

```
Categories Collections        Time    #Examples
          Nat. Inst. [179]   Apr-2021    193K
          FLAN [67]          Sep-2021    4.4M
          P3 [180]           Oct-2021   12.1M
  Task    Super Nat. Inst. [88] Apr-2022 5M
          MVPCorpus [181]    Jun-2022    41M
          xP3 [94]           Nov-2022    81M
          OIG[182]           Mar-2023    43M
          HH-RLHF [183]      Apr-2022    160K
          HC3 [184]          Jan-2023    87K
  Chat    ShareGPT [153]     Mar-2023    90K
          Dolly [185]        Apr-2023    15K
          OpenAssistant [186] Apr-2023   161K
          Self-Instruct [147] Dec-2022   82K
          Alpaca [187]       Mar-2023    52K
Synthetic Guanaco [188]      Mar-2023    535K
          Baize [189]        Apr-2023    158K
          BELLE [190]        Apr-2023    1.5M
```

TABLE 4: A list of available collections for alignment.

| Dataset | Release Time | #Examples |
| --- | --- | --- |
| Summarize from Feedback [129] | Sep-2020 | 193K |
| SHP [191] | Oct-2021 | 385K |
| WebGPT Comparisons [81] | Dec-2021 | 19K |
| Stack Exchange Preferences [192] | Dec-2021 | 10M |
| HH-RLHF [183] | Apr-2022 | 169K |
| Sandbox Alignment Data [193] | May-2023 | 169K |
| CValues [194] | Jul-2023 | 145K |
| PKU-SafeRLHF [195] | Oct-2023 | 330K |

## Links

- Previous part: [3.2 Commonly Used Corpora for Pre-training (part 1)](/papers/llm-survey/3-2-commonly-used-corpora-for-pre-training-part-1.md)
- Next section: [3.3 Commonly Used Datasets for Fine-tuning](/papers/llm-survey/3-3-commonly-used-datasets-for-fine-tuning.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
