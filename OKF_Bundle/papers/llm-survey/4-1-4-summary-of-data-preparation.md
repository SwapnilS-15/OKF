---
type: Paper Section
title: "4.1.4 Summary of Data Preparation"
description: "LLM Survey, 4 PRE-TRAINING › 4.1 Data Collection and Preparation › 4.1.4 Summary of Data Preparation, p. 21."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["4 PRE-TRAINING", "4.1 Data Collection and Preparation", "4.1.4 Summary of Data Preparation"]
pages: [21, 21]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=21"
    title: "A Survey of Large Language Models, p. 21"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.1.4 Summary of Data Preparation

*A Survey of Large Language Models › 4 PRE-TRAINING › 4.1 Data Collection and Preparation › 4.1.4 Summary of Data Preparation · p. 21*

[p. 21]

In this part, we summarize the general procedure and key points to prepare pre-training data for LLMs, which are detailed in the following three aspects.

• Data collection. It is suggested to include diverse data sources in the pre-training data. Although Falcon [171] shows that webpages alone can be employed to train powerful LLMs, a more typical approach is to also incorporate diverse high-quality text like code, books, scientific papers, etc. If a LLM is specialized with a certain skill, the proportion of corresponding data source should be increased accordingly. For example, Gopher [64] and Chinchilla [34] are trained with approximately 40% of data from books. PaLM [44] and LaMDA [68] use approximately 50% conversational data.

• Data cleaning. After data collection, it is crucial to clean the raw corpus to enhance its quality as possible. First, deduplication is commonly used in existing work [99, 171, 248]. Second, low-quality text, toxic content, and data with privacy concerns should be removed at different granularities (e.g., document, passage or sentence). In practice, both heuristic and classifier-based methods can be employed for quality and toxicity filtering (e.g., CCNet [260], fast-Text [261], and Data-Juicer [262]). Third, with the cleaned data, one can further unify or specify the format for pre-training data, and perform the tokenization by training the tokenizer on the filtered and deduplicated corpus with libraries like SentencePiece [245].

• Data scheduling. With the preprocessed data, the next step is to determine the data mixture and the specific order of data for pre-training LLMs. To determine both settings, a practical way is to first train several small language models with multiple candidate plans and then select a good plan among them [59]. Overall, it is more difficult to find a suitable data curriculum. In practice, one can monitor the performance of intermediate model checkpoints on specific evaluation benchmarks, and dynamically tune the data mixture and distribution during pre-training. In this process, it is also useful to explore the potential relations between data sources and model abilities to instruct the design of data curriculum.

curriculum. For example, “2T webpage tokens → 500B code tokens” means that the LLM is firstly trained with 2T webpage tokens and subsequently with 500B code data tokens.

## Links

- Topic: [Self-supervised pre-training](/topics/self-supervised-pretraining.md)
- Parent section: [4.1 Data Collection and Preparation](/papers/llm-survey/4-1-data-collection-and-preparation.md)
- Previous section: [4.1.3 Data Scheduling](/papers/llm-survey/4-1-3-data-scheduling-part-2.md)
- Next section: [4.2 Architecture](/papers/llm-survey/4-2-architecture.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
