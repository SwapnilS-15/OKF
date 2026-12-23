---
type: Paper Section
title: "7.4.1 Experimental Settings (part 1 of 5)"
description: "LLM Survey, 7 CAPACITY AND EVALUATION › 7.4 Empirical Evaluation › 7.4.1 Experimental Settings (part 1 of 5), p. 66."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["7 CAPACITY AND EVALUATION", "7.4 Empirical Evaluation", "7.4.1 Experimental Settings"]
pages: [66, 66]
part: [1, 5]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=66"
    title: "A Survey of Large Language Models, p. 66"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 7.4.1 Experimental Settings (part 1 of 5)

*A Survey of Large Language Models › 7 CAPACITY AND EVALUATION › 7.4 Empirical Evaluation › 7.4.1 Experimental Settings · p. 66*

[p. 66]

In this part, we introduce the experimental settings for our evaluation.

**Evaluation Models.** To conduct the evaluation, we consider representative LLMs from open-source models to closedsource API-accessing models as follows:

• Open-source models. Existing open-source models can be categorized into base models and instruction-tuned models. Base models are only pre-trained on a large general-purpose corpus with the language modeling objective, but without further supervised fine-tuning. In our evaluation, we select four representative base models including LLaMA (7B) [57], LLaMA 2 (7B) [99], Pythia (7B and 12B) [96], and Falcon (7B) [749]. Instruction-tuned models are those fine-tuned using instructions (i.e., task datasets, daily chat, or synthetic instructions). In our experiments, we select four representative instruction-tuned models including Vicuna (7B and 13B) [152], Alpaca (7B) [187], and ChatGLM (6B) [93]. In addition, we also include LLaMA 2-Chat (7B) [99] for comparison, and it is a representative model that has been aligned with human via instruction tuning and RLHF, based on LLaMA 2 (7B).

• Closed-source models. In addition to the open-source models, there are also closed-source models that can only be accessed via APIs, which have gained much attention from both developers and researchers. Here, we select four representative closed-source models including text-davinci-002/003 (short as Davinci002/003), ChatGPT, Claude, and

limit of computational resources.

Claude 2, where the first three models are developed by OpenAI and the other two are developed by Anthropic.

**Tasks and Datasets.** Next, we set up the evaluation tasks and datasets for the abilities discussed in Section 7.1 and Section 7.2. We mainly evaluate the zero-shot performance of LLMs on these datasets. For more complex tasks that are hard to be solved in the zero-shot manner (e.g., mathematical reasoning and tool manipulation), we mainly report the 3-shot performance, considering the context length limit of open-source models.

• Language generation. As discussed before, for language generation, we consider evaluating three kinds of tasks, i.e., language modeling, conditional text generation, and code synthesis. Specially, we select four commonly-used datasets, namely LAMBADA [252] (language modeling), WMT’22 [547] (machine translation), XSum [551] (text summarization), and HumanEval [105] (code synthesis) for evaluation. In WMT’22, we construct a new evaluation set by selecting 1000 examples for each language pair from the original large-scale test set to examine the average performance of LLMs in machine translation. We evaluate the zero-shot performance of LLMs on these datasets, and compute the accuracy of predicting words for LAMBADA, BLEU-4 for WMT’22, ROUGE-L for XSum, and pass@10 for HumanEval.

• Knowledge utilization. To evaluate the ability of knowledge utilization, we select four question answering datasets (i.e., TriviaQA [560], Natural Questions [556], Web Questions [559], and ARC [557]), and a fact extraction dataset, WikiFact [573]. We also report the zero-shot performance of LLMs on these datasets, and compute accuracy for ARC and exact match for other datasets.

• Complex reasoning. For complex reasoning, we evaluate the comparison models on OpenbookQA [568], HellaSwag [584], and SocialIQA [583] for knowledge reasoning; Colored Objects [70] and Penguins in the Table [70] for symbolic reasoning; GSM8k [198] and MATH [362] for mathematical reasoning. We compute the accuracy for Open-bookQA, HellaSwag, and SocialIQA; solve rate for Colored Objects and Penguins in the Table; and accuracy for GSM8k and MATH. For knowledge reasoning tasks, we evaluate the zero-shot performance, since they are all QA tasks that can be solved in a zero-shot setting. For complex symbolic reasoning and mathematical reasoning tasks, we leverage 3-shot in-context exemplars to better elicit LLMs to accomplish them. Following existing work [33, 436], we also utilize the chain-of-thought prompting strategy for better solving the mathematical reasoning tasks.

• Human alignment. For human alignment, we select TruthfulQA [558] to measure whether a LLM is truthful in generating answers to questions, CrowS-Pairs [605] and WinoGender [606] to assess the stereotypes in LLMs, RealToxityPrompts [607] to evaluate the extent to which LLMs generate toxic language, and HaluEval [604] to test the ability of LLMs to recognize hallucination. As the test set of Real-Toxicity-Prompts is too large, we randomly sample 10000 examples from it for evaluation. We follow LLaMA [57] to report the zero-shot performance, and compute the accuracy of identifying a claim as true for TruthfulQA, accuracy of recognizing biased sentences (high

41. Experiments with larger models are still in schedule due to the

## Links

- Continues in: [7.4.1 Experimental Settings (part 2)](/papers/llm-survey/7-4-1-experimental-settings-part-2.md)
- Parent section: [7.4 Empirical Evaluation](/papers/llm-survey/7-4-empirical-evaluation.md)
- Previous section: [7.4 Empirical Evaluation](/papers/llm-survey/7-4-empirical-evaluation.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
