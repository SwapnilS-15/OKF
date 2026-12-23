---
type: Paper Section
title: "7.1.3 Complex Reasoning (part 1 of 3)"
description: "LLM Survey, 7 CAPACITY AND EVALUATION › 7.1 Basic Ability › 7.1.3 Complex Reasoning (part 1 of 3), p. 60."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["7 CAPACITY AND EVALUATION", "7.1 Basic Ability", "7.1.3 Complex Reasoning"]
pages: [60, 60]
part: [1, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=60"
    title: "A Survey of Large Language Models, p. 60"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 7.1.3 Complex Reasoning (part 1 of 3)

*A Survey of Large Language Models › 7 CAPACITY AND EVALUATION › 7.1 Basic Ability › 7.1.3 Complex Reasoning · p. 60*

[p. 60]

Complex reasoning refers to the ability of understanding and utilizing supporting evidence or logic to derive conclusions or make decisions [51, 52]. According to the type of involved logic and evidence in the reasoning process, we consider dividing existing evaluation tasks into three major categories, namely knowledge reasoning, symbolic reasoning, and mathematical reasoning.

**Knowledge Reasoning.** The knowledge reasoning tasks rely on logical relations and evidence about factual knowledge to answer the given question. Existing work mainly uses specific datasets to evaluate the reasoning capacity of the corresponding type of knowledge, e.g., CSQA [506]/StrategyQA [199] for commonsense knowledge reasoning and ScienceQA [567] for science knowledge reasoning. In addition to the accuracy of the predicted results, existing work [567] has also evaluated the quality of the generated reasoning process, via automatic metrics (e.g., BLEU) or human evaluation. Typically, these tasks require LLMs to perform step-by-step reasoning based on factual knowledge, until reaching the answer to the given question. To elicit the step-by-step reasoning ability, chain-of-thought (CoT) prompting strategy [33] has been proposed for enhancing the complex reasoning capacity of LLMs. As discussed in Section 6.3, CoT involves the intermediate reasoning steps, which can be manually created [33] or automatically generated [676], into the prompts to guide LLMs to perform multi-step reasoning. Such a way largely improves the reasoning performance of LLMs, leading to new state-of-the-art results on several complex knowledge reasoning tasks [33, 56, 528]. Further, after reformulating

knowledge reasoning tasks into code generation tasks, researchers have found that the performance of LLMs can be further improved [226], especially with the LLMs pre-trained on code. However, due to the complexity of knowledge reasoning tasks, the performance of current LLMs still lags behind human results on tasks such as commonsense reasoning [33, 56, 677]. As a common type of mistakes, LLMs might generate inaccurate intermediate steps, leading to a wrong final result. To address this issue, existing work has proposed special decoding or ensemble strategies to improve the accuracy of the whole reasoning chain [429, 430].

**Symbolic Reasoning**. The symbolic reasoning tasks mainly focus on manipulating the symbols in a formal rule setting to fulfill some specific goal [51], where the operations and rules may have never been seen by LLMs during pre-training. Existing work [33, 432, 507] commonly evaluates LLMs on the task of last letter concatenation and coin flip, where the evaluation examples require the same reasoning steps as the in-context examples (called in-domain test) or more steps (called out-of-domain test). For an example of the out-of-domain test, LLMs could only see the examples with two words in context, but it requires LLMs to concatenate the last letters of three or more words. Typically, the accuracy of the generated symbols is adopted to evaluate the performance of LLMs on these tasks. Thus, LLMs need to understand the semantic relations among the symbolic operations and their composition in complex scenarios. However, under the out-of-domain setting, as LLMs have not seen the complex compositions of symbolic operations and rules (e.g., twice the number of operations in context examples), it is hard for LLMs to capture their accurate meanings. To solve this issue, existing studies incorporate scratchpad [593, 678] and tutor [679] strategies to help LLMs better manipulate symbolic operations, for generating longer and more complex reasoning processes. Another line of research work utilizes the formal programming language to represent the symbolic operations and rules, which requires LLMs to generate code and perform the reasoning process by executing it with external interpreters. Such a way can decompose the complex reasoning process into code synthesis and program execution for LLMs and interpreters, respectively, leading to a simplified reasoning process with yet more accurate results [436].

**Mathematical Reasoning.** The mathematical reasoning tasks need to comprehensively utilize mathematical knowledge, logic, and computation for solving problems or generating proof statements. Existing mathematical reasoning tasks can be mainly categorized into math problem solving and automated theorem proving. For math problem solving tasks, SVAMP [594], GSM8k [198] and MATH [362] datasets are commonly used for evaluation, where LLMs need to generate accurate concrete numbers or equations to answer the mathematical problem. As these tasks also require multi-step reasoning, the CoT prompting strategy has been widely adopted for LLMs to improve the reasoning performance [33]. As another practical strategy, continu-

## Links

- Topic: [Mathematical reasoning](/topics/mathematical-reasoning.md)
- Continues in: [7.1.3 Complex Reasoning (part 2)](/papers/llm-survey/7-1-3-complex-reasoning-part-2.md)
- Parent section: [7.1 Basic Ability](/papers/llm-survey/7-1-basic-ability.md)
- Previous section: [7.1.2 Knowledge Utilization](/papers/llm-survey/7-1-2-knowledge-utilization-part-3.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
