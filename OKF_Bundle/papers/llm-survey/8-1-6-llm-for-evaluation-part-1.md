---
type: Paper Section
title: "8.1.6 LLM for Evaluation (part 1 of 2)"
description: "LLM Survey, 8 APPLICATIONS › 8.1 LLM for Research Community › 8.1.6 LLM for Evaluation (part 1 of 2), pp. 76–77."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["8 APPLICATIONS", "8.1 LLM for Research Community", "8.1.6 LLM for Evaluation"]
pages: [76, 77]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=76"
    title: "A Survey of Large Language Models, pp. 76–77"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 8.1.6 LLM for Evaluation (part 1 of 2)

*A Survey of Large Language Models › 8 APPLICATIONS › 8.1 LLM for Research Community › 8.1.6 LLM for Evaluation · pp. 76–77*

[p. 76]

While human evaluation can generally offer reliable quality assessment, it is also often hindered by high annotation costs, significant time requirements, and annotation inconsistencies [881]. In contrast, automatic evaluation can be employed as a scalable alternative to human evaluation. Traditional automatic evaluations have relied on referencebased metrics (e.g., BLEU and ROUGE). Recently, with the emergence of LLMs as general task solvers highlights their potential as automatic evaluators [649, 729], making it promising to conduct LLM based evaluation. In the following part, we will introduce the recent progress on LLM for evaluation, including evaluation formats, methods, metaevaluation, and the remaining issues.

**Evaluation Formats.** Depending on the type of evaluation outcome, the evaluation format can be categorized into score-based evaluation and language-based evaluation. Scorebased evaluation employs measurable metrics to assign quality scores (e.g., ratings or rankings) for evaluated texts. A prevalent way is to conduct pairwise comparison, where LLMs are used to determine the partial order relation of

candidate texts following specific guidelines [352, 649, 729], which greatly simplifies the evaluation task. However, it may face the inefficiency issue when scaling up the number of candidates [729]. When high-quality reference texts are available during evaluation, LLMs can be instructed to score texts under the guidance provided by references [718, 729, 730]. On the other hand, language-based evaluation focuses on generating critiques and suggestions, offering qualitative explanation beyond simple quantitative scoring [369, 377, 882, 883]. It is particularly useful for gathering language feedback signals for human alignment tuning [369, 882]. Furthermore, it can evolve into a multi-turn interaction framework, where LLM-based evaluators provide natural language feedback to existing solutions from task solvers [884]. This framework evaluates the ability of LLMs to leverage language feedback for refining self-generated solutions.

**Evaluation Methods.** A common method for LLM-based evaluation involves prompting LLMs with specific instructions. To further improve the quality of LLM-based evaluation, recent work proposes to prompt LLMs with varied contexts to generate diverse evaluation feedback. These contexts vary in aspects such as the candidate order [649, 729], evaluation perspectives [885, 886] (e.g., relevance, clarity, originality), and evaluation explanation [649]. The generated multiple evaluation feedbacks are then aggregated to produce a final evaluation result, which makes the evaluation process less prone to biases from individual feedback and allows for a more thorough evaluation by covering a wider range of evaluation aspects. To further improve the quality of the single-model evaluation, recent studies also develop multi-agent collaboration frameworks [886–888] or fine-tune LLMs as specified evaluators [369, 377, 882, 883, 889]. In a multi-model collaboration mode, different LLMs evaluate the candidates by engaging in discussions to align preferences and reach a consensus [887, 888]. This method helps reduce the potential biases in individual models through the consensus reached by multiple agents. Another approach to improving single-model evaluation is to specialize LLMs as scores or critics through finetuning [369, 377, 882, 883, 889]. This process involves creating datasets annotated with preferences and feedback from humans or proficient LLMs. These datasets are then used to train evaluation-oriented models, enabling them to generate pairwise preference or language feedback. The specialized LLM evaluators demonstrate competitive performance with fewer parameters [377, 883, 889].

**Meta-Evaluation.** To effectively assess the quality of LLM-based evaluators, meta-evaluation benchmarks have been introduced, for gauging the agreement with human preferences and the fairness of the evaluations made by LLMs [649, 729, 886, 890, 891]. As a representative benchmark, MT-Bench [729] evaluates the agreement between LLMs and human judgments, demonstrating that GPT-4 aligns closely with human preferences in no-tie comparisons on 80 multi-turn questions. In addition, to address potential biases arising from subjective human evaluations, LLMBar [890] manually designs outputs that are objectively worse but superficially appealing, which could mislead

[p. 77]

evaluators. The evaluation results reveal that even the most advanced LLMs still fall short of human-level evaluation in the challenging setting.

## Links

- Continues in: [8.1.6 LLM for Evaluation (part 2)](/papers/llm-survey/8-1-6-llm-for-evaluation-part-2.md)
- Parent section: [8.1 LLM for Research Community](/papers/llm-survey/8-1-llm-for-research-community.md)
- Previous section: [8.1.5 KG-Enhanced LLM](/papers/llm-survey/8-1-5-kg-enhanced-llm-part-2.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
