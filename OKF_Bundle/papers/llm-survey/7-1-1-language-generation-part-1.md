---
type: Paper Section
title: "7.1.1 Language Generation (part 1 of 4)"
description: "LLM Survey, 7 CAPACITY AND EVALUATION › 7.1 Basic Ability › 7.1.1 Language Generation (part 1 of 4), p. 56."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["7 CAPACITY AND EVALUATION", "7.1 Basic Ability", "7.1.1 Language Generation"]
pages: [56, 56]
part: [1, 4]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=56"
    title: "A Survey of Large Language Models, p. 56"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 7.1.1 Language Generation (part 1 of 4)

*A Survey of Large Language Models › 7 CAPACITY AND EVALUATION › 7.1 Basic Ability › 7.1.1 Language Generation · p. 56*

[p. 56]

According to the task definition, existing tasks about language generation can be roughly categorized into language modeling, conditional text generation, and code synthesis tasks. Note that code synthesis is not a typical NLP task, we include it for discussion because it can be directly solved by a number of LLMs (trained on code data) in a similar generation approach as natural language text.

**Language Modeling.** As the most fundamental ability of LLMs, language modeling aims to predict the next token based on the previous tokens [1], which mainly focuses on the capacity of basic language understanding and generation. For evaluating such an ability, typical language modeling datasets that existing work uses include Penn Treebank [540], WikiText-103 [541], and the Pile [166], where the metric of perplexity is commonly used for evaluating the model performance under the zero-shot setting. Empirical studies [55, 93] show that LLMs bring substantial performance gains over the previous state-of-the-art methods on these evaluation datasets. To better test the modeling capacity of long-range dependencies in text, the LAMBADA dataset [252] has been introduced, where LLMs are required to predict the last word of sentences based on a paragraph of context. Then, the accuracy and perplexity of the predicted last words are employed to evaluate LLMs. As shown in existing work, the performance on the language modeling tasks typically follows the scaling law [30], which means that scaling language models would improve the accuracy and reduce the perplexity.

**Conditional Text Generation.** As an important topic in language generation, conditional text generation [48] focuses on generating texts satisfying specific task demands based on the given conditions, typically including machine translation [626], text summarization [550], and question answering [559]. To measure the quality of the generated text, automatic metrics (e.g., Accuracy, BLEU [627] and ROUGE [628]) and human ratings have been typically used for evaluating the performance. Due to the powerful language generation capabilities, LLMs have achieved remarkable performance on existing datasets and benchmarks. For instance, GPT-4 exhibits comparable performance as commercial translation products, even for the translation task of languages that are with significant linguistic distance [629]. On news summarization tasks (i.e., CNN/DM and XSUM),

LLMs also demonstrate comparable performance with human freelance writers [630]. Despite the rapid progress on model capacity, there are increasing concerns on the feasibility of existing automatic metrics to faithfully assess the performance of LLMs in conditional text generation tasks [630–632]. As the alternatives to automatic metrics, recent studies also propose to incorporate LLMs as generation evaluators to examine the quality of the generated content [152, 633, 634]. Moreover, researchers also explore more challenging language generation tasks for LLMs, such as structured data generation [451] and long text generation [46, 635, 636].

**Code Synthesis.** In addition to generating high-quality natural language text, existing LLMs also show strong abilities to generate formal language, especially computer programs (i.e., code) that satisfy specific conditions, called code synthesis [637]. Unlike natural language generation, as the generated code can be directly checked by execution with corresponding compilers or interpreters, existing work mostly evaluates the quality of the generated code from LLMs by calculating the pass rate against the test cases, i.e., pass@k. Recently, several code benchmarks focusing on functional correctness are proposed to assess the code synthesis abilities of LLMs, such as APPS [376], HumanEval [105], and MBPP [223]. Typically, they consist of diverse programming problems, with text specification and test cases for correctness checking. To improve such an ability, it is key to fine-tuning (or pre-training) LLMs on code data, which can effectively adapt LLMs to code synthesis tasks [86]. In addition, existing work has proposed new strategies to generate code, e.g., sampling multiple candidate solutions [223] and planning-guided decoding [638], which can be considered as the imitation of bug-fixing and code-planning processes by programmers. Impressively, LLMs have recently shown competitive performance with humans by achieving a ranking of the top 28% among users on the programming contest platform Codeforces [114]. Further, GitHub Copilot has been released to assist programming in coding IDEs (e.g., Visual Studio and JetBrains IDEs), which can support a variety of languages including Python, JavaScript, and Java. A viewpoint article entitled “The End of Programming” [639] in Communications of the ACM has discussed the impact of AI programming in the field of computer science, emphasizing an important shift towards the highly adaptive LLM as a new atomic unit of computation.

## Links

- Continues in: [7.1.1 Language Generation (part 2)](/papers/llm-survey/7-1-1-language-generation-part-2.md)
- Parent section: [7.1 Basic Ability](/papers/llm-survey/7-1-basic-ability.md)
- Previous section: [7.1 Basic Ability](/papers/llm-survey/7-1-basic-ability.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
