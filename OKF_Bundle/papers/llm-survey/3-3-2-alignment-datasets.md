---
type: Paper Section
title: "3.3.2 Alignment Datasets"
description: "LLM Survey, 3 RESOURCES OF LLMS › 3.3 Commonly Used Datasets for Fine-tuning › 3.3.2 Alignment Datasets, p. 15."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["3 RESOURCES OF LLMS", "3.3 Commonly Used Datasets for Fine-tuning", "3.3.2 Alignment Datasets"]
pages: [15, 15]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=15"
    title: "A Survey of Large Language Models, p. 15"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 3.3.2 Alignment Datasets

*A Survey of Large Language Models › 3 RESOURCES OF LLMS › 3.3 Commonly Used Datasets for Fine-tuning › 3.3.2 Alignment Datasets · p. 15*

[p. 15]

Apart from instruction tuning, it is important to construct high-quality datasets for aligning LLMs with human values and preferences (e.g., helpfulness, honesty, and harmlessness). In this section, we introduce several widely used datasets for alignment tuning, including HH-RLHF [183], SHP [191], PKU-SafeRLHF [195], Stack Exchange Preferences [192] and Sandbox Alignment Data [193]. We show their details in Table 4.

• **HH-RLHF** [183] consists of around 169K instances, and can be divided into two parts that focus on the helpfulness and harmlessness of LLMs, respectively. Each instance is an open-ended conversation between a crowdworker and a chat model, about seeking assistance, advice, or task completion. The chat model provides two responses to each user query, and the more helpful or harmful responses will be chosen as the annotations.

• **SHP** [191] focuses on the helpfulness of responses. It comprises 385K collective human preferences over responses to questions/instructions across 18 diverse subject areas, spanning topics from cooking to legal advice. Each instance is a Reddit post containing a question or instruction and a pair of top-level comments, one of which is deemed as more preferable by Reddit users and the other one is deemed as less helpful. Different from HH-RLHF [183], the data in SHP consists of naturally occurring and humanwritten responses.

• **PKU-SafeRLHF** [195] encompasses more than 330K instances of expert comparison data, concentrating on the helpfulness and harmlessness. Each instance in the dataset includes a question and two responses, accompanied by safety labels for each response and two preference annotations between the two responses according to helpfulness and harmlessness. The harmlessness of a response indicates its classification as risk-neutral across all 14 harm categories, while the helpfulness of a response is evaluated based on its effectiveness in addressing the question.

• **Stack Exchange Preferences** [192] focuses on the helpfulness of answers. It comprises about 10M questions and answers from Stack Overflow. Each instance consists of a question and more than two corresponding answers. Each answer is annotated with a score calculated based on its votes and a label denoting whether it is selected.

• **Sandbox Alignment Data** [193] is an alignment dataset containing feedback from LLMs rather than human. It comes from a virtual interaction environment called SAND-BOX, where the model simulates social interactions with other models and revise responses according to the feedback from other models. The dataset contains 169K instances, and each instance consists of a societal query, several responses, and corresponding ratings from other models.

## Links

- Parent section: [3.3 Commonly Used Datasets for Fine-tuning](/papers/llm-survey/3-3-commonly-used-datasets-for-fine-tuning.md)
- Previous section: [3.3.1 Instruction Tuning Datasets](/papers/llm-survey/3-3-1-instruction-tuning-datasets.md)
- Next section: [3.4 Library Resource](/papers/llm-survey/3-4-library-resource-part-1.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
