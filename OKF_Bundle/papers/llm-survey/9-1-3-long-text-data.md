---
type: Paper Section
title: "9.1.3 Long Text Data"
description: "LLM Survey, 9 ADVANCED TOPICS › 9.1 Long Context Modeling › 9.1.3 Long Text Data, p. 79."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["9 ADVANCED TOPICS", "9.1 Long Context Modeling", "9.1.3 Long Text Data"]
pages: [79, 79]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=79"
    title: "A Survey of Large Language Models, p. 79"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 9.1.3 Long Text Data

*A Survey of Large Language Models › 9 ADVANCED TOPICS › 9.1 Long Context Modeling › 9.1.3 Long Text Data · p. 79*

[p. 79]

To further enhance the long context modeling capacity, it typically requires continual pre-training with specially curated long text data. Next, we discuss how to prepare the long text data from the two aspects of quantity and quality.

• Quantity effect. Different from the pre-training phase that requires vast amounts of data, a small amount of longtext data for continual pre-training is sufficient for context window extension [259]. Several studies show that LLMs have obtained the capability of utilizing distant information via large-scale pre-training data, and thus it only needs to adapt for extended context windows during continual pre-training [955]. Typically, it has shown that LLaMA-2-7B or LLaMA-2-13B can achieve a context window length of over 100K tokens and effective context utilization [955] with the training on several billion tokens. However, the ability to handle short text of LLMs may be affected to some extent [259].

• Quality effect. In addition to the quantity, the quality of long text data is essential to long context modeling for LLMs. For instance, LongWanjuan [956] categorize long texts into holistic, aggregated, and chaotic long texts based on three metrics, i.e., coherence, cohesion, and complexity, and they show that removing chaotic data and keeping coherent and cohesive data are useful to enhance the long text modeling capacities of LLMs. Further, up-sampling cohesive data can lead to further improvement. In addition, when preparing long text data, data mixture should be carefully adjusted for avoiding large distribution drift with the original pre-training data.

In addition to the studies based on vanilla Transformer, there are a surge of Transformer variants with efficient attentions and other efficient architectures, aiming to alleviate the high computational costs for modeling long texts. These studies are discussed in Section 4.2.1 and Section 4.2.2. Furthermore, context compression and prompting techniques (e.g., iterative reasoning [957]) have also been proven to be a viable strategy for handling long text tasks [957–960], without the need of model adaption.

## Links

- Parent section: [9.1 Long Context Modeling](/papers/llm-survey/9-1-long-context-modeling.md)
- Previous section: [9.1.2 Adapting Context Window](/papers/llm-survey/9-1-2-adapting-context-window.md)
- Next section: [9.2 LLM-empowered Agent](/papers/llm-survey/9-2-llm-empowered-agent.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
