---
type: Paper Section
title: "1 INTRODUCTION (part 4 of 4)"
description: "LLM Survey, 1 INTRODUCTION (part 4 of 4), pp. 3–4."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["1 INTRODUCTION"]
pages: [3, 4]
part: [4, 4]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=3"
    title: "A Survey of Large Language Models, pp. 3–4"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 1 INTRODUCTION (part 4 of 4)

*A Survey of Large Language Models › 1 INTRODUCTION · pp. 3–4*

[p. 3]

Despite the progress and impact, the underlying principles of LLMs are still not well explored. Firstly, it is mysterious why emergent abilities occur in LLMs, instead of smaller PLMs. As a more general issue, there lacks a deep, detailed investigation of the key factors that contribute to the superior abilities of LLMs. It is important to study when and how LLMs obtain such abilities [47]. Although there are some meaningful discussions about this problem [31, 47], more principled investigations are needed to uncover the “secrets“ of LLMs. Secondly, it is difficult for the research community to train capable LLMs. Due to the huge demand of computation resources, it is very costly to carry out repetitive, ablating studies for investigating the effect of various strategies for training LLMs. Indeed, LLMs are mainly trained by industry, where many important training details (e.g., data collection and cleaning) are not revealed to the public. Thirdly, it is challenging to align LLMs with human values or preferences. Despite the capacities, LLMs are also likely to produce toxic, fictitious, or harmful contents. It requires effective and efficient control approaches to eliminating the potential risk of the use of LLMs [46].

Faced with both opportunities and challenges, it needs more attention on the research and development of LLMs. In order to provide a basic understanding of LLMs, this survey

1. Note that a LLM is not necessarily more capable than a small PLM,

3. https://www.bing.com/new

[p. 4]

conducts a literature review of the recent advances in LLMs from four major aspects, including pre-training (how to pre-train a capable LLM), adaptation (how to effectively adapt pre-trained LLMs for better use), utilization (how to use LLMs for solving various downstream tasks) and capability evaluation (how to evaluate the abilities of LLMs and existing empirical findings). We thoroughly comb the literature and summarize the key findings, techniques, and methods of LLMs. For this survey, we also create a GitHub project website by collecting the supporting resources for LLMs, at the link [https://github.com/RUCAIBox/LLMSurvey](https://github.com/RUCAIBox/LLMSurvey). We are also aware of several related review articles on PLMs or LLMs [32, 36, 38, 39, 43, 48–54]. These papers either discuss PLMs or some specific (or general) aspects of LLMs. Compared with them, we focus on the techniques and methods to develop and use LLMs and provide a relatively comprehensive reference to important aspects of LLMs.

The remainder of this survey is organized as follows: Section 2 introduces the background for LLMs and the evolution of GPT-series models, followed by the summarization of available resources for developing LLMs in Section 3. Sections 4, 5, 6, and 7 review and summarize the recent progress from the four aspects of pre-training, adaptation, utilization, and capacity evaluation, respectively. Then, Section 8 discusses the practical guide for prompt design, and Section 9 reviews the applications of LLMs in several representative domains. Finally, we conclude the survey in Section 10 by summarizing the major findings and discuss the remaining issues for future work.

## Links

- Previous part: [1 INTRODUCTION (part 3)](/papers/llm-survey/1-introduction-part-3.md)
- Next section: [2 OVERVIEW](/papers/llm-survey/2-overview.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
