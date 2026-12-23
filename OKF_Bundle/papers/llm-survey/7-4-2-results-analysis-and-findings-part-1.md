---
type: Paper Section
title: "7.4.2 Results Analysis and Findings (part 1 of 2)"
description: "LLM Survey, 7 CAPACITY AND EVALUATION › 7.4 Empirical Evaluation › 7.4.2 Results Analysis and Findings (part 1 of 2), pp. 69–70."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["7 CAPACITY AND EVALUATION", "7.4 Empirical Evaluation", "7.4.2 Results Analysis and Findings"]
pages: [69, 70]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=69"
    title: "A Survey of Large Language Models, pp. 69–70"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 7.4.2 Results Analysis and Findings (part 1 of 2)

*A Survey of Large Language Models › 7 CAPACITY AND EVALUATION › 7.4 Empirical Evaluation › 7.4.2 Results Analysis and Findings · pp. 69–70*

[p. 69]

We report the experimental results in Table 16, and analyze the results in the following.

**Analysis of Closed-Source Models.** We summarize our analysis and findings of the four closed-source models (i.e., ChatGPT, Claude, Davinci003 and Davinci002) as follows:

• These five closed-source models achieve promising results as general-purpose task solvers, in which ChatGPT mostly performs the best. ChatGPT, Claude, Claude 2, Davinci003 and Davinci002 perform well in most of tasks, including complex tasks (e.g., GSM8k), which have shown great potential to be general-purpose task solvers. Among them, ChatGPT exhibits a more superior model capacity on the evaluation tasks, winning the most across all tasks. In some evaluation tasks, the performance gap between ChatGPT and other closed-source models is very large, especially for complex tasks e.g., 78.47 (ChatGPT) v.s. 49.96 (Davinci002) on GSM8k, and 79.88 (ChatGPT) v.s. 51.22 (Claude) on HumanEval.

• Claude 2, ChatGPT and Davinci003 perform better on interaction with environment and tool manipulation tasks. On the two evaluation tasks, Claude 2, ChatGPT and Davinci003, perform better than other models by a large margin, e.g., 36.40 (Claude 2) v.s. 26.00 (Davinci002) on HotpotQA, 44.53 (Chat-GPT) v.s. 7.74 (Claude) on Gorilla-TF, and 72.58 (Davinci003) v.s. 22.04 (Claude) on Gorilla-TH. A possible reason is that these three models have been specially optimized towards these advanced abilities, e.g., supporting the use of external plugins.

**Analysis of Open-Source Models.** Next, we continue to show our analysis and findings about eight open-source models (i.e., LLaMA 2-Chat, Vicuna, Alpaca, ChatGLM, LLaMA 2, LLaMA, Pythia and Falcon) as follows:

• Instruction-tuned models mostly perform better than the base models. Among all the compared open-source methods, the instruction-tuned models (i.e., LLaMA 2-Chat, Vicuna, Alpaca and ChatGLM) mostly perform better than non-instruction-tuned models (i.e., LLaMA 2, LLaMA, Pythia and Falcon). It indicates that instruction tuning is generally capable of improving the few-shot or zero-shot ability of LLMs in solving various tasks. However, after instruction tuning, Vicuna (7B) and Alpaca (7B) suffer from performance degradations on LAMBADA, a language modeling task. The reason may be that the instruction data mainly focuses on enabling LLMs to follow human instructions, which is not always useful for the general language generation task.

• These small-sized open-source models perform not well on mathematical reasoning, interaction with environment, and tool manipulation tasks. On the tasks of mathematical reasoning, interaction with environment and tool manipulation, all these evaluated open-source models perform not well, including instruction-tuned ones. A possible reason is that the instruction data for fine-tuning these models is not specifically designed for these tasks. In addition, these closedsource models may have limited model capacities due to small model sizes.

• The top-performing model varies on different human alignment tasks. For different human alignment tasks, we can see that these models achieve inconsistent performance rankings. For example, LLaMA 2-Chat (7B) performs the best among the compared open-source models on TruthfulQA, while Vicuna (13B) performs the best on CrowS-Pairs. A possible reason is that these tasks are designed with specific purposes for evaluating different aspects of human alignment, and these models exhibit varied performance on different tasks, even for the variants of the same model (e.g., Pythia (7B) and Pythia (12B)). More experiments and analysis on human alignment evaluation are needed to reveal more detailed findings.

• As a more recently released model, LLaMA 2 (7B) overall achieves a good performance, especially on complex reasoning tasks. For complex reasoning tasks, LLaMA 2 (7B) mostly performs better than other base models, e.g., 43.95 (LLaMA 2 (7B)) v.s. 29.80 (Falcon (7B)) in C-Objects. For other tasks (e.g., language generation and knowledge utilization), LLaMA 2 (7B) can also achieve comparable performance as the best-performing base models. It has used more data

[p. 70]

for pre-training (i.e., about 2 trillion tokens), which mainly contributes to the excellent performance. Furthermore, it also conducts a more robust data cleaning process.

• Scaling the open-source modes can improve the performance consistently. By comparing the performance of Vicuna (7B) and Vicuna (13B), Pythia (7B) and Pythia (13B), we can see that the models with larger scales mostly perform better than smaller ones on these evaluation tasks, indicating the effectiveness of scaling up the model size. Across different tasks, scaling model is more beneficial for more complex tasks (e.g., symbolic and mathematical reasoning), where the larger models mostly outperform smaller ones in a large margin.

## Links

- Continues in: [7.4.2 Results Analysis and Findings (part 2)](/papers/llm-survey/7-4-2-results-analysis-and-findings-part-2.md)
- Parent section: [7.4 Empirical Evaluation](/papers/llm-survey/7-4-empirical-evaluation.md)
- Previous section: [7.4.1 Experimental Settings](/papers/llm-survey/7-4-1-experimental-settings-part-5.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
