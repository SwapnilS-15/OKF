---
type: Paper Section
title: "7.3.1 Comprehensive Evaluation Benchmarks"
description: "LLM Survey, 7 CAPACITY AND EVALUATION › 7.3 Benchmarks and Evaluation Approaches › 7.3.1 Comprehensive Evaluation Benchmarks, p. 63."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["7 CAPACITY AND EVALUATION", "7.3 Benchmarks and Evaluation Approaches", "7.3.1 Comprehensive Evaluation Benchmarks"]
pages: [63, 63]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=63"
    title: "A Survey of Large Language Models, p. 63"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 7.3.1 Comprehensive Evaluation Benchmarks

*A Survey of Large Language Models › 7 CAPACITY AND EVALUATION › 7.3 Benchmarks and Evaluation Approaches › 7.3.1 Comprehensive Evaluation Benchmarks · p. 63*

[p. 63]

Recently, several comprehensive benchmarks [70, 362, 522] have been released for the evaluation of LLMs. In this part, we introduce several widely used benchmarks, i.e., MMLU, BIG-bench, HELM, and a series of human exam benchmarks.

• MMLU [362] is a versatile benchmark for large-scale evaluation of multi-task knowledge understanding, covering a wide range of knowledge domains from mathematics and computer science to humanities and social sciences. The difficulties of these tasks vary from basic to advanced. As shown in existing work, LLMs mostly outperform small models by a substantial margin on this benchmark [35, 56, 57, 69], which shows the scaling law in model size. More recently, GPT-4 achieves a remarkable record (86.4% in 5- shot setting) in MMLU, which is significantly better than the previous state-of-the-art models [46].

• BIG-bench [70] is a collaborative benchmark intended to probe existing LLMs from various aspects. It comprises 204 tasks that encompass a broad range of topics, including linguistics, childhood development, mathematics, commonsense reasoning, biology, physics, social bias, software development, and so on. By scaling the model size, LLMs can even outperform the average human performance under the few-shot setting on 65% of tasks in BIG-bench [56]. Considering the high evaluation cost of the entire benchmark, a lightweight benchmark BIG-bench-Lite has been proposed, which contains 24 small yet diverse and challenging tasks from BIG-bench. Additionally, the BIG-bench hard (BBH) benchmark [363] has been proposed to concentrate on investigating the currently unsolvable tasks of LLMs by selecting the challenging tasks in which LLMs exhibit inferior performance compared to humans. Since BBH becomes more difficult, small models mostly achieve performance close to random. As a comparison, CoT prompting can elicit the abilities of LLMs to perform step-by-step reasoning for enhancing the performance, even exceeding the average human performance in BBH.

• HELM [522] is a comprehensive benchmark that currently implements a core set of 16 scenarios and 7 categories of metrics. It is built on top of many prior studies, conducting a holistic evaluation of language models. As shown in

the experimental results of HELM, instruction tuning can consistently boost the performance of LLMs in terms of accuracy, robustness, and fairness. Further, for reasoning tasks, the LLMs that have been pre-trained on the code corpus show superior performance.

• Human-level test benchmarks aim to evaluate the comprehensive ability of LLMs with questions designed for testing humans, such as AGIEval [710], MMCU [711], M3KE [712], C-Eval [713] and Xiezhi [714]. These benchmarks encompass a wide range of domains, difficulty levels, and languages to provide a comprehensive evaluation of LLMs’ general capabilities. Compared to publicly available models, models offering API services (e.g., GPT-4, ChatGPT, Claude) demonstrate superior performance compared to publicly available models on these evaluation benchmarks. As the bestperforming model in evaluations, GPT-4 surpasses average human performance in AGIEval [710]. However, it still lags behind the top human performance on these challenging benchmarks. Hence, there remains ample room for further enhancements in the overall abilities of LLMs, particularly for publicly accessible models.

The above benchmarks cover a variety of mainstream evaluation tasks and real-world human exam questions for the evaluation of LLMs. Also, there are several benchmarks that focus on evaluating specific abilities of LLMs, such as TyDiQA [737] for multilingual knowledge utilization and MGSM [526] for multilingual mathematical reasoning. To conduct the evaluation, one can select suitable benchmarks according to specific goals. In addition, there are also several open-source evaluation frameworks for researchers to evaluate LLMs on existing benchmarks or extend new tasks for customized evaluations, such as Language Model Evaluation Harness [738] and OpenAI Evals [46]. Further, some researchers also construct continuously updated leaderboards by aggregating representative benchmarks, to compare the performance of existing LLMs, such as Open LLM Leaderboard [709]. The above benchmarks and leaderboards provide important references to demonstrate the basic and advanced abilities of LLMs. We will give more deep discussions on pros and cons on evaluation approaches in Section 7.3.2.

## Links

- Topic: [BIG-bench](/topics/big-bench.md)
- Topic: [MMLU](/topics/mmlu.md)
- Parent section: [7.3 Benchmarks and Evaluation Approaches](/papers/llm-survey/7-3-benchmarks-and-evaluation-approaches.md)
- Previous section: [7.3 Benchmarks and Evaluation Approaches](/papers/llm-survey/7-3-benchmarks-and-evaluation-approaches.md)
- Next section: [7.3.2 Evaluation Approaches](/papers/llm-survey/7-3-2-evaluation-approaches-part-1.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
