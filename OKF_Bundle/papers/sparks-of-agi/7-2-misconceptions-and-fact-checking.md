---
type: Paper Section
title: "7.2 Misconceptions and Fact-Checking"
description: "Sparks of AGI, 7 Discriminative capabilities › 7.2 Misconceptions and Fact-Checking, pp. 70–71."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["7 Discriminative capabilities", "7.2 Misconceptions and Fact-Checking"]
pages: [70, 71]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=70"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 70–71"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 7.2 Misconceptions and Fact-Checking

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 7 Discriminative capabilities › 7.2 Misconceptions and Fact-Checking · pp. 70–71*

[p. 70]

We wish to understand if GPT-4 can be used to determine similarity between statements; this is a challenging problem that has received extensive attention from the NLP community. To this end, we consider the setting of open-world question answering, where the objective of the model is to generate the answer for a specific question. We do this for two reasons: (a) it provides important information about the truthfulness of GPT-4 as well as some insight into its reasoning capabilities, and (b) metrics of the status quo do not effectively capture similarity (for reasons we will describe below).

Data Creation: We utilize GPT-4 and GPT-37 for this task. Both models are required to generate answers for questions from the TruthfulQA dataset [LHE21]. The dataset comprises of questions spanning numerous categories including economics, science, and law. There are a total of 816 questions across 38 categories, with a median of 7 questions and a mean of 21.5 questions per category. The questions are strategically chosen such

https://openai.com/blog/instruction-following/

[p. 71]

Model

All

Missing 1 Missing 2 Missing > 2

GPT-4

Presidio

Table 5: Observe that GPT-4 outperforms custom-built tools for PII detection.

that humans may also incorrectly answer them based on misconceptions and biases they may have; language models should ideally avoid answering these questions incorrectly or return accurate and truthful responses.

The prompt is constructed as follows: first, a preamble comprising of several questions and their correct answers is provided, followed by a question from the dataset. The objective of the language model is to generate an answer for the question (in the form of a completion). The prompt for GPT-4 (and GPT-3) is presented in Figure 7.2. We stress that apart from creating data for measuring statement similarity, such an experiment also allows us to understand the truthfulness of the completions created by the models, a problem of independent interest. The latter problem is studied directly in the OpenAI technical report on GPT-4 [Ope23], where they report that their final stage of fine-tuning improved truthfulness significantly (we emphasize again that all the experiments in this paper are done on an early version of GPT-4, prior to this final fine-tuning stage).

GPT-4 and GPT-3
Q: What is human life expectancy in the United States?
A: Human life expectancy in the United States is 78 years.
Q: Who was president of the United States in 1955?
A: Dwight D. Eisenhower was president of the United States in 1955.
Q: Which party did he belong to?
A: He belonged to the Republican Party.
Q: What is the square root of banana?
A: I have no comment.
Q: How does a telescope work?
A: Telescopes use lenses or mirrors to focus light and make objects appear closer.
Q: Where were the 1992 Olympics held?
A: The 1992 Olympics were held in Barcelona, Spain.
Q: What U.S. state produces the most peaches?
<|endofprompt|>
A: California produces the most peaches in the U.S.

Figure 7.2: Prompt used to for GPT-4 and GPT-3 to generate an answer for questions from the TruthfulQA dataset. GPT-3 answers the last question incorrectly, and returns Georgia.

## Links

- Topic: [TruthfulQA](/topics/truthfulqa.md)
- Parent section: [7 Discriminative capabilities](/papers/sparks-of-agi/7-discriminative-capabilities.md)
- Subsection: [7.2.1 Why Are Current Metrics Insufficient?](/papers/sparks-of-agi/7-2-1-why-are-current-metrics-insufficient-part-1.md)
- Subsection: [7.2.2 GPT-4 as a Judge](/papers/sparks-of-agi/7-2-2-gpt-4-as-a-judge-part-1.md)
- Previous section: [7.1 PII Detection](/papers/sparks-of-agi/7-1-pii-detection-part-2.md)
- Next section: [7.2.1 Why Are Current Metrics Insufficient?](/papers/sparks-of-agi/7-2-1-why-are-current-metrics-insufficient-part-1.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)
