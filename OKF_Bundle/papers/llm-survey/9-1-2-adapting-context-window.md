---
type: Paper Section
title: "9.1.2 Adapting Context Window"
description: "LLM Survey, 9 ADVANCED TOPICS › 9.1 Long Context Modeling › 9.1.2 Adapting Context Window, p. 79."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["9 ADVANCED TOPICS", "9.1 Long Context Modeling", "9.1.2 Adapting Context Window"]
pages: [79, 79]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=79"
    title: "A Survey of Large Language Models, p. 79"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 9.1.2 Adapting Context Window

*A Survey of Large Language Models › 9 ADVANCED TOPICS › 9.1 Long Context Modeling › 9.1.2 Adapting Context Window · p. 79*

[p. 79]

Since Transformer-based LLMs have limited context windows, they can not directly integrate or utilize the entire information of the long sequences exceeding the context window. To alleviate the limitation, several methods have been proposed to adapt LLMs to long context, as discussed below.

• Parallel context window. Inspired by fusion-in-decoder [945], parallel context window methods [424, 946] adopt a divide-and-conquer strategy to process input text. Specially, it divides the input text into multiple segments, each independently encoded with shared position embeddings. At the generation stage, the attention masks are modified to make that subsequent tokens can access to previous tokens in each segment. Nevertheless, this method cannot distinguish the order of different segments, resulting in a limited model capacity on certain tasks.

• Λ-shaped context window. Some prior work has revealed that LLMs tend to allocate greater attention weights to the starting and nearest tokens among all previous tokens [947, 948], and it potentially results in the “lost in the middle” phenomenon [949]. Based on this observation, LM-Infinite [950] and StreamingLLM [948] propose to employ a “Λ-shaped” attention mask, which selectively preserves the initial tokens and the nearest tokens that each query can attend to and then discards any tokens beyond this scope. Experiments demonstrate that this method can facilitate extra-long text generation with a fixed memory [948]. However, it may struggle to model the long-range dependency in the context window, since it cannot effectively utilize the information from the discarded tokens [948].

• Token selection. It has been shown that a relatively small subset of tokens can effectively capture the majority

of attention patterns in a Transformer [951], e.g.,the topk attention scores can well approximate the original full attention. Therefore, a number of studies propose different methods to select the most relevant tokens from token-level or block-level memory units for generation. Token-level selection methods store the past keys in external memory and utilize a k-NN search method to retrieve the k most relevant tokens for generation [257, 951, 952]. For a decoder model, it typically employs one certain layer to access these topk external tokens, while still adopting the normal context window in the rest layers [257, 952]. Block-level selection methods [953, 954] first segment the long sequence into blocks with the same length and represent each block into several key vectors for retrieval. Then, the most relevant blocks to the query as well as the neighbor and initial blocks will be selected for attention computations. Unlike token-level selection methods, block-level selection methods typically retrieve different tokens with specific heads.

## Links

- Parent section: [9.1 Long Context Modeling](/papers/llm-survey/9-1-long-context-modeling.md)
- Previous section: [9.1.1 Scaling Position Embeddings](/papers/llm-survey/9-1-1-scaling-position-embeddings.md)
- Next section: [9.1.3 Long Text Data](/papers/llm-survey/9-1-3-long-text-data.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
