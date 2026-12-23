---
type: Paper Section
title: "7.3.2 Evaluation Approaches (part 4 of 5)"
description: "LLM Survey, 7 CAPACITY AND EVALUATION › 7.3 Benchmarks and Evaluation Approaches › 7.3.2 Evaluation Approaches (part 4 of 5), p. 65."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["7 CAPACITY AND EVALUATION", "7.3 Benchmarks and Evaluation Approaches", "7.3.2 Evaluation Approaches"]
pages: [65, 65]
part: [4, 5]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=65"
    title: "A Survey of Large Language Models, p. 65"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 7.3.2 Evaluation Approaches (part 4 of 5)

*A Survey of Large Language Models › 7 CAPACITY AND EVALUATION › 7.3 Benchmarks and Evaluation Approaches › 7.3.2 Evaluation Approaches · p. 65*

[p. 65]

**Evaluation of Specialized LLMs.** Specialized LLMs refer to the model checkpoints specially adapted to some domains or applications like healthcare [354] and finance [739]. As special task solvers, specialized LLMs will be tested not only on general abilities (e.g., basic ability like complex reasoning and advanced ability like human alignment), but also on specific abilities related to their designated domains or applications. For this purpose, one often needs to construct specific benchmarks tailored for the target domains or applications. Then, these domain-specific benchmarks can be combined with general benchmarks to conduct both comprehensive and targeted evaluation for specialized LLMs. For example, MultiMedQA [354] is a specific benchmark in healthcare, which includes medical examinations and healthcare questions. In this work [354], MultiMedQA has been combined with MMLU [362] to assess the performance of specialized LLMs for healthcare, such as Med-PaLM [354]. Similarly, FLUE [739] constructs a benchmark for finance, spanning from financial sentiment

analysis to question answering. It has been used collaboratively with BBH [363] to evaluate finical LLMs like BloombergGPT [358].

**Pros and Cons of Different Evaluation Approaches**. In the above, we have discussed different evaluation approaches to assess the abilities of LLMs. Next, we simply analyze the pros and cons of each evaluation approach.

• Benchmark-based approach. This evaluation approach can leverage existing benchmarks for assessing the performance of LLMs. The tasks involved in these benchmarks often contain sufficient test samples to measure the core abilities (e.g., reasoning). The whole evaluation procedure can be (almost) automatic, and it is convenient to carry out test experiments for various base LLMs, especially useful for monitoring the performance of model checkpoints during pre-training. However, LLMs are often sensitive to the evaluation settings, including the question prompts, zero-shot or few-shot tests, and the answer parsing methods. Thus, one should take possible influencing factors into consideration when conducting the evaluation experiments. The evaluation results should be noted with the adopted evaluation settings. Another issue is the data contamination [56, 740], i.e., the test data itself or relevant content has been contained in the pre-training corpora. This phenomenon has become increasingly severe since more and more open data has been collected for developing LLMs.

• Human-based approach. Human evaluation offers several advantages when assessing the capabilities of LLMs to solve real-world tasks. One of the key benefits is its ability to directly reflect the actual abilities of LLMs. Based on feedback and experiences from real users, human evaluation provides a more direct measure of LLMs’ performance in real-world scenarios. Further, it can conduct more flexible and diverse evaluation tasks based on human evaluators. For instance, users can submit various queries and test the abilities of LLMs according to their own task cognition. It allows for a deep understanding of the strengths and weaknesses of LLMs across different types of tasks and contexts. However, human evaluation also has inherent limitations that could potentially affect its accuracy and consistency. Factors such as personalized tastes and varying education levels among evaluators can introduce biases or even inconsistencies in the evaluation process. In some cases, users’ judgments are likely to be subjective, which may not reflect the true capabilities of the LLMs. Moreover, conducting robust and reliable human evaluations often requires a large number of evaluators, which can be very expensive and time-consuming. In addition, human evaluation is often not reproducible, making it infeasible to extend existing evaluation results or track the progress of LLMs.

• Model-based approach. As a surrogate for human-based approaches, model-based approaches serve to diminish the reliance on human involvement, and enable more efficient and scalable evaluation. In addition, LLMs can provide meaningful explanations for the assigned rating scores, thereby enhancing the interpretability of evaluations. Despite their scalability and explanability, model-based approaches have been found to suffer from several issues, including position, verbosity, and self-enhancement bias [729]. Specially, position bias (i.e., the order to present the re-

## Links

- Previous part: [7.3.2 Evaluation Approaches (part 3)](/papers/llm-survey/7-3-2-evaluation-approaches-part-3.md)
- Continues in: [7.3.2 Evaluation Approaches (part 5)](/papers/llm-survey/7-3-2-evaluation-approaches-part-5.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
