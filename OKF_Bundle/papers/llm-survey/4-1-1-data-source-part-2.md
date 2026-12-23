---
type: Paper Section
title: "4.1.1 Data Source (part 2 of 2)"
description: "LLM Survey, 4 PRE-TRAINING › 4.1 Data Collection and Preparation › 4.1.1 Data Source (part 2 of 2), p. 18."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["4 PRE-TRAINING", "4.1 Data Collection and Preparation", "4.1.1 Data Source"]
pages: [18, 18]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=18"
    title: "A Survey of Large Language Models, p. 18"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.1.1 Data Source (part 2 of 2)

*A Survey of Large Language Models › 4 PRE-TRAINING › 4.1 Data Collection and Preparation › 4.1.1 Data Source · p. 18*

[p. 18]

• Scientific text. The exploration of science by humans has been witnessed by the increasing growth of scientific publications. In order to enhance the understanding of scientific knowledge for LLMs [35, 218], it is useful to incorporate a scientific corpus for model pre-training [35, 218]. By pre-training on a vast amount of scientific text, LLMs can achieve impressive performance in scientific and reasoning tasks [219]. To construct the scientific corpus, existing efforts mainly collect arXiv papers, scientific textbooks, math webpages, and other related scientific resources. Due to the complex nature of data in scientific fields, such as mathematical symbols and protein sequences, specific tokenization and preprocessing techniques are usually required to transform these different formats of data into a unified form that can be processed by language models.

• Code. Program synthesis has been widely studied in the research community [105, 220–223], especially the use of PLMs trained on code [176, 224]. However, it remains challenging for these PLMs (e.g., GPT-J [176]) to generate highquality and accurate programs. Recent studies [105, 223] have found that training LLMs on a vast code corpus can lead to a substantial improvement in the quality of the synthesized programs. The generated programs can successfully pass expert-designed unit-test cases [105] or solve competitive programming questions [114]. In general, two types of code corpora are commonly used for pre-training LLMs. The first source is from programming question answering communities like Stack Exchange [225]. The second source is from public software repositories such as GitHub [86, 105, 223], where code data (including comments and docstrings) are collected for utilization. Compared to natural language text, code is in the format of a programming language, corresponding to long-range dependencies and accurate execution logic [226]. A recent study [47] also speculates that training on code might be a source of complex reasoning abilities (e.g., chain-of-thought ability [33]). Furthermore, it has been shown that formatting reasoning tasks into code can help LLMs generate more accurate results [226].

## Links

- Topic: [Code generation](/topics/code-generation.md)
- Previous part: [4.1.1 Data Source (part 1)](/papers/llm-survey/4-1-1-data-source-part-1.md)
- Next section: [4.1.2 Data Preprocessing](/papers/llm-survey/4-1-2-data-preprocessing-part-1.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
