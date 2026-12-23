---
type: Paper Section
title: "9.2.3 Discussion"
description: "LLM Survey, 9 ADVANCED TOPICS › 9.2 LLM-empowered Agent › 9.2.3 Discussion, p. 81."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["9 ADVANCED TOPICS", "9.2 LLM-empowered Agent", "9.2.3 Discussion"]
pages: [81, 81]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=81"
    title: "A Survey of Large Language Models, p. 81"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 9.2.3 Discussion

*A Survey of Large Language Models › 9 ADVANCED TOPICS › 9.2 LLM-empowered Agent › 9.2.3 Discussion · p. 81*

[p. 81]

Despite the huge success, there still remain several technical challenges that limit the development and application of LLM-based agents. In this part, we discuss the remaining challenges from the perspective of computational burden, human alignment, complex capability extension, and robustness.

**Computational Costs.** With the ever-increasing capabilities of LLMs [821], their performance on agent applications demonstrate promising performance. However, it also introduces significant issues in terms of efficiency due to the high computational demands and intricate interaction mechanisms involved. Furthermore, in multi-agent systems with numerous LLM instances, as the number of agents increases, this issue would be more severe, since the communication network within multi-agent systems also becomes increasingly complex. Therefore, more effective and efficient communication protocols and architectures are essential to support the heightened coordination demands among agents.

**Robustness and Trustworthiness.** The deployment of LLM-based agent systems necessitates robustness and trustworthiness [973]. The system should be resilient against adversarial inputs from various modalities such as text, image, or audio. Incorporating existing techniques like adversarial training, data augmentation, and sample detection to increase sensitivity to aggressive information in the input can fortify the system’s security. Concurrently, it is challenging to ensure the credibility of LLM-based agents given the severe hallucination issues inherently rooted in LLMs. While existing methods such as constrained decoding during inference and external knowledge integration can mitigate these issues to some extent [974], further exploration of efficient and effective alignment methods is necessary to develop reliable agent systems.

## Links

- Topic: [Tool use and LLM agents](/topics/tool-use.md)
- Parent section: [9.2 LLM-empowered Agent](/papers/llm-survey/9-2-llm-empowered-agent.md)
- Previous section: [9.2.2 Applications](/papers/llm-survey/9-2-2-applications.md)
- Next section: [9.3 Analysis and Optimization for Model Training](/papers/llm-survey/9-3-analysis-and-optimization-for-model-training.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
