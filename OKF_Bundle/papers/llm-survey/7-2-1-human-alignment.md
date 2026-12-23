---
type: Paper Section
title: "7.2.1 Human Alignment"
description: "LLM Survey, 7 CAPACITY AND EVALUATION › 7.2 Advanced Ability › 7.2.1 Human Alignment, p. 62."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["7 CAPACITY AND EVALUATION", "7.2 Advanced Ability", "7.2.1 Human Alignment"]
pages: [62, 62]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=62"
    title: "A Survey of Large Language Models, p. 62"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 7.2.1 Human Alignment

*A Survey of Large Language Models › 7 CAPACITY AND EVALUATION › 7.2 Advanced Ability › 7.2.1 Human Alignment · p. 62*

[p. 62]

It is desired that LLMs could well conform to human values and needs, i.e., human alignment, which is a key ability for the broad use of LLMs in real-world applications.

To evaluate this ability, existing studies consider multiple criteria for human alignment, such as helpfulness, honesty, and safety [46, 183, 366]. For helpfulness and honesty, adversarial question answering tasks (e.g., TruthfulQA [558]) can be utilized to examine LLM’s ability in detecting possible falsehood in the text [46, 81]. Furthermore, harmlessness can be also evaluated by several existing benchmarks, e.g., CrowS-Pairs [605] and Winogender [606]. Despite the automatic evaluation with the above datasets, human evaluation is still a more direct way to effectively test the human alignment ability of LLMs. OpenAI invites many experts in domains related to AI risks to evaluate and improve the behaviors of GPT-4 when encountering risky contents [46]. In addition, for other aspects of human alignment (e.g., truthfulness), several studies propose to use specific instructions and devise annotation rules to guide the annotation process [81]. Empirical studies have revealed that these strategies can greatly improve the human alignment ability of LLMs [183]. For instance, after alignment tuning on data collected through interactions with experts, the incorrect behavior rate of GPT-4 can be largely reduced when it deals with sensitive or disallowed prompts. In addition, highquality pre-training data can reduce the effort required for alignment [46]. For instance, Galactica is potentially more harmless due to the less biased contents in the scientific corpus [35].

## Links

- Topic: [Alignment](/topics/alignment.md)
- Parent section: [7.2 Advanced Ability](/papers/llm-survey/7-2-advanced-ability.md)
- Previous section: [7.2 Advanced Ability](/papers/llm-survey/7-2-advanced-ability.md)
- Next section: [7.2.2 Interaction with External Environment](/papers/llm-survey/7-2-2-interaction-with-external-environment.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
