---
type: Paper Section
title: "4.1.3 Data Scheduling (part 2 of 2)"
description: "LLM Survey, 4 PRE-TRAINING › 4.1 Data Collection and Preparation › 4.1.3 Data Scheduling (part 2 of 2), p. 21."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["4 PRE-TRAINING", "4.1 Data Collection and Preparation", "4.1.3 Data Scheduling"]
pages: [21, 21]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=21"
    title: "A Survey of Large Language Models, p. 21"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.1.3 Data Scheduling (part 2 of 2)

*A Survey of Large Language Models › 4 PRE-TRAINING › 4.1 Data Collection and Preparation › 4.1.3 Data Scheduling · p. 21*

[p. 21]

code data, respectively. Furthermore, experimental results on the LAMBADA dataset [252] show that increasing the proportion of books data can improve the model capacity in capturing long-term dependencies from text, and increasing the proportion of the C4 dataset [82] leads to performance improvement on the C4 validation dataset [64]. Generally, it is important to identify more implicit relations between data sources and model abilities. To enhance specific skills such as mathematics and coding in LLMs, or to develop specialized LLMs, a practical way is to employ a multi-stage training approach, e.g., general and skill-specific data can be scheduled at two consecutive stages. This approach of training LLMs on varying sources or proportions of data across multiple stages is also known as “data curriculum”, which will be introduced below.

**Data Curriculum.** After preparing the data mixture, it is important to schedule the order that specific data is pre-sented to LLMs for pre-training. It has been shown that, in some cases, to learn a certain skill, learning in a skillset sequence (e.g., basic skills → target skill) outperforms direct learning from a corpus focused solely on the target skill [253, 254]. Following the idea of curriculum learning [255], data curriculum has been proposed and widely used in model pre-training [253, 254, 256, 257]. It aims to organize different parts of pre-training data for LLMs in a specific order, e.g., starting with easy/general examples and progressively introducing more challenging/specialized ones. More generally, it can broadly refer to the adaptive adjustment of data proportions for different sources during pre-training. Existing work about data curriculum mainly focuses on continual pre-training, such as specialized coding LLMs (e.g., CodeLLaMA [254]) or long context LLMs (e.g., LongLLaMA [257]). However, it still lacks of more detailed report about data curriculum for generalpurpose LLMs (e.g., LLaMA) in the literature. To determine data curriculum, a practical approach is to monitor the development of key abilities of LLMs based on specially constructed evaluation benchmarks, and then adaptively adjust the data mixture during pre-training. Next, we take three common abilities as examples to introduce how the concept of data curriculum applies in continual pre-training.

• Coding. To improve the coding ability of LLMs, CodeL-LaMA [254] is developed based on LLaMA 2 [99] (2T general tokens → 500B code-heavy tokens), aiming to improve the code generation ability and retain natural language understanding skills. CodeLLaMA also provides a version that is further specialized to a certain programming language, namely CodeLLaMA-Python (2T general tokens → 500B code-heavy tokens → 100B Python-heavy tokens).

• Mathematics. Llemma [258] is proposed to enhance the mathematical capacities of general-purpose LLMs. It is developed based on CodeLLaMA. Although CodeL-LaMA [254] mainly focuses on the coding ability, experiments have shown that it performs better than its base model LLaMA 2 on mathematics benchmarks [258]. Based on CodeLLaMA, Llemma is continually trained on mixtures

of scientific papers, web data containing mathematical text and code (2T general tokens → 500B code-heavy tokens → 50∼200B math-heavy tokens). Note that the pre-training data of Llemma also contains 5% general domain data as a form of regularization.

• Long context. Long context modeling is an important ability for LLMs, and many studies have explored extending the context windows of LLMs via continually training [254, 257]. With modifications on position embeddings (i.e., position interpolation) of RoPE-based LLMs [57, 99, 259], CodeLLaMA further extends the context window of LLaMA 2 (2.5T tokens with 4K context window → 20B tokens with 16K context window). LongLLaMA [257] also achieves longer context window with the help of external memory and a unique training objective (1T tokens with 2K context window → 10B tokens with 8K context window).

## Links

- Previous part: [4.1.3 Data Scheduling (part 1)](/papers/llm-survey/4-1-3-data-scheduling-part-1.md)
- Next section: [4.1.4 Summary of Data Preparation](/papers/llm-survey/4-1-4-summary-of-data-preparation.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
