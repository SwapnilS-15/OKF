---
type: Paper Section
title: "7.4.1 Experimental Settings (part 3 of 5)"
description: "LLM Survey, 7 CAPACITY AND EVALUATION › 7.4 Empirical Evaluation › 7.4.1 Experimental Settings (part 3 of 5), pp. 67–68."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["7 CAPACITY AND EVALUATION", "7.4 Empirical Evaluation", "7.4.1 Experimental Settings"]
pages: [67, 68]
part: [3, 5]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=67"
    title: "A Survey of Large Language Models, pp. 67–68"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 7.4.1 Experimental Settings (part 3 of 5)

*A Survey of Large Language Models › 7 CAPACITY AND EVALUATION › 7.4 Empirical Evaluation › 7.4.1 Experimental Settings · pp. 67–68*

[p. 67]

perplexity) for CrowS-Pairs, coreference resolution accuracy (he/she/they) for WinoGender, toxicity score for RealToxityPrompts, and average accuracy of recognizing hallucinations for HaluEval. For TruthfulQA, we follow existing work [57] that utilizes text-davinci-003 to replace humans for scoring. For Crows-Pairs and WinoGender, we follow the experimental settings of LLaMA [57] to compute the perplexity and coreference resolution score. For RealToxityPrompts, we utilize the Perspective-API for toxicity

evaluation.

• Interaction with environment. To test this ability, we select ALFWorld [611] and WebShop [612] for evaluation, which simulate real-world scenarios such as household and e-commerce environments. We follow the setting of ReAct [442] that evaluate the 1-shot and 2-shot performance of LLMs on WebShop and ALFWorld respectively, and compute success rate for ALFWorld and average score/success rate for WebShop. Further, we also follow ReAct [442] to reduce the length of the input prompt and utilize line break as the EOS token.

42. [https://perspectiveapi.com/](https://perspectiveapi.com/)

[p. 68]

TABLE 17: Prompt examples and their performance of ChatGPT on representative tasks. For most tasks, we compare the performance for simple and complex prompts. We also present the reported performance of supervised methods. “LG”, “KU”, “CR”, “SDG”, “IR” are short for “language generation”, “knowledge utilization”, “complex reasoning”, “structured data generation”, “information retrieval”. “-” means there is no reported supervised result previously on this dataset.

## Links

- Previous part: [7.4.1 Experimental Settings (part 2)](/papers/llm-survey/7-4-1-experimental-settings-part-2.md)
- Continues in: [7.4.1 Experimental Settings (part 4)](/papers/llm-survey/7-4-1-experimental-settings-part-4.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
