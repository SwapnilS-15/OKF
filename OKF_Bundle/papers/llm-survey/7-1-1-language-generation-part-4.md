---
type: Paper Section
title: "7.1.1 Language Generation (part 4 of 4)"
description: "LLM Survey, 7 CAPACITY AND EVALUATION › 7.1 Basic Ability › 7.1.1 Language Generation (part 4 of 4), pp. 57–58."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["7 CAPACITY AND EVALUATION", "7.1 Basic Ability", "7.1.1 Language Generation"]
pages: [57, 58]
part: [4, 4]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=57"
    title: "A Survey of Large Language Models, pp. 57–58"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 7.1.1 Language Generation (part 4 of 4)

*A Survey of Large Language Models › 7 CAPACITY AND EVALUATION › 7.1 Basic Ability › 7.1.1 Language Generation · pp. 57–58*

[p. 57]

OpenDialKG [553], ChatGPT underperforms a fine-tuned GPT-2 on BLEU and ROUGE-L metrics, while earning more favor from human judgment [640]. Furthermore, existing work argues that even human evaluation may not be robust enough [630, 631, 641, 642]. In some cases, it is difficult to achieve a high level of consensus among human annotators [631], and there is also a large gap between the annotation quality of crowdworkers and experts [641, 642]. Thus, how to conduct reliable evaluation for language generation tasks in the era of LLMs has become a fundamental yet challenging research topic. Recently, increasing research work proposes to leverage LLMs to improve the evaluation quality of the generated texts. Specially, LLMs can be used to improve the evaluation quality of existing metrics. For example, Para-Ref [643] augments various automatic metrics by leveraging LLMs to paraphrase existing references into semantically equivalent references with diverse expressions. Further, LLMs are widely employed as the evaluators of text

generation in a reference-free manner, including evaluating a single prediction [633, 634, 644] or comparing several candidates [152, 645–647]. Nevertheless, LLMs may expose bias (e.g., order bias or preference for LLM-generated texts over human-written texts) as language generation evaluators, demonstrating disparities when compared to human evaluation [634, 648, 649].

[p. 58]

Unreliable Generation Evaluation

LLMs have been capable of generating texts with a comparable quality to human-written texts, which however might be underestimated by automatic reference-based metrics. As an alternative evaluation approach, LLMs can serve as language generation evaluators to evaluate a single text, compare multiple candidates, and improve existing metrics. However, this evaluation approach still needs more inspections and examinations in real-world tasks.

• Underperforming specialized generation. Although LLMs have learned general language patterns to generate coherent text, their proficiency in generation might be constrained when dealing with a specialized domain or task. For instance, a language model that has been trained on general web articles may face challenges when generating a medical report which involves many medical jargon and methods. Intuitively, domain knowledge should be critical for model specialization. However, it is not easy to inject such specialized knowledge into LLMs. As discussed in recent analyses [47, 650], when LLMs are trained to exhibit some specific ability that allows them to excel in some areas, they might struggle in others. Such an issue is related to catastrophic forgetting [651, 652] in training neural networks, which refers to the conflict phenomenon of integrating new and old knowledge. Similar cases also occur in human alignment of LLMs, where “alignment tax” [66] (e.g., a potential loss in the in-context learning ability) has to be paid for aligning to human values and needs. Moreover, due to the limitations of sequence modeling architecture, LLMs still face challenges in the understanding and generation of structured data. Consequently, they often fall behind task-specific models on complex structured data tasks, such as knowledge-base question answering and semantic parsing [451, 653]. Therefore, it is important to develop effective model specialization methods that can flexibly adapt LLMs to various task scenarios, meanwhile retaining the original abilities as possible.

Underperforming Specialized Generation

LLMs may fall short in mastering generation tasks that require domain-specific knowledge or generating structured data. It is non-trivial to inject specialized knowledge into LLMs, meanwhile maintaining the original abilities of LLMs.

## Links

- Previous part: [7.1.1 Language Generation (part 3)](/papers/llm-survey/7-1-1-language-generation-part-3.md)
- Next section: [7.1.2 Knowledge Utilization](/papers/llm-survey/7-1-2-knowledge-utilization-part-1.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
