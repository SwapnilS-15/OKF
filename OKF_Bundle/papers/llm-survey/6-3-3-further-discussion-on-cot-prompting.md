---
type: Paper Section
title: "6.3.3 Further Discussion on CoT Prompting"
description: "LLM Survey, 6 UTILIZATION › 6.3 Chain-of-Thought Prompting › 6.3.3 Further Discussion on CoT Prompting, pp. 53–54."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["6 UTILIZATION", "6.3 Chain-of-Thought Prompting", "6.3.3 Further Discussion on CoT Prompting"]
pages: [53, 54]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=53"
    title: "A Survey of Large Language Models, pp. 53–54"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 6.3.3 Further Discussion on CoT Prompting

*A Survey of Large Language Models › 6 UTILIZATION › 6.3 Chain-of-Thought Prompting › 6.3.3 Further Discussion on CoT Prompting · pp. 53–54*

[p. 53]

In this part, we present discussions regarding two fundamental questions related to CoT prompting, i.e., “when does CoT prompting work for LLMs” and “why can LLMs perform CoT reasoning”.

**When CoT Prompting Works For LLMs?** Since CoT reasoning is an emergent ability [31], it only has a positive effect on sufficiently large models (typically containing 10B or more parameters [33]) but not on small models. Moreover, since CoT prompting augments the standard prompting with intermediate reasoning steps, it is mainly effective for the tasks that require step-by-step reasoning [33], e.g., arithmetic reasoning, commonsense reasoning, and symbolic reasoning. Whereas, for other tasks that do not rely on complex reasoning, CoT prompting might lead to worse performance than standard prompting [431], e.g., MNLI-m/mm, SST-2, and QQP from GLUE [279]. Interestingly, it seems that the performance gain brought by CoT prompting could be significant only when standard prompting yields poor results [33].

**Why LLMs Can Perform CoT Reasoning?** As the second question, we discuss the underlying mechanism of CoT prompting in the following two aspects.

• The source of CoT reasoning ability. Regarding the source of CoT reasoning capability, it is widely hypothesized that it can be attributed to training on code since models trained on it show a strong reasoning ability [47, 522, 523]. Intuitively, code data is well organized with algorithmic logic and programming flow, which may be useful to improve the reasoning performance of LLMs. However, this hypothesis still

[p. 54]

lacks publicly reported evidence of ablation experiments (with and without training on code). In addition, instruction tuning seems not to be the key reason for obtaining the CoT reasoning ability, since it has been empirically shown that instruction tuning on non-CoT data does not improve the performance on held-out CoT reasoning benchmarks [69].

• The effect of CoT prompting components. The major distinction between CoT prompting and standard prompting is the incorporation of reasoning paths prior to the final answer. Thus, some researchers investigate the effects of different components in the reasoning paths. Specifically, a recent study identifies three key components in CoT prompting, namely symbols (e.g., numerical quantities in arithmetic reasoning), patterns (e.g., equations in arithmetic reasoning), and text (i.e., the rest of tokens that are not symbols or patterns) [524]. It is shown that the latter two parts (i.e., patterns and text) are essential to the model performance, and removing either one would lead to a significant performance drop. However, the correctness of symbols and patterns does not seem critical. Further, there exists a symbiotic relationship between text and patterns: the text helps LLMs to generate useful patterns, and patterns aid LLMs to understand tasks and generate texts that help solve them [524].

In summary, CoT prompting provides a general and flexible approach to eliciting the reasoning ability of LLMs. There are also some preliminary attempts to extend this technique to solve multimodal [525] and multilingual tasks [526].

## Links

- Topic: [Chain-of-thought (CoT) prompting](/topics/chain-of-thought-prompting.md)
- Topic: [Code generation](/topics/code-generation.md)
- Topic: [Codex](/topics/codex.md)
- Parent section: [6.3 Chain-of-Thought Prompting](/papers/llm-survey/6-3-chain-of-thought-prompting.md)
- Previous section: [6.3.2 Improved CoT Prompting Strategies](/papers/llm-survey/6-3-2-improved-cot-prompting-strategies-part-2.md)
- Next section: [6.4 Planning](/papers/llm-survey/6-4-planning.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
