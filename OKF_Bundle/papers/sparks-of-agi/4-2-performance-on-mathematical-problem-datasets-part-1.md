---
type: Paper Section
title: "4.2 Performance on mathematical problem datasets (part 1 of 2)"
description: "Sparks of AGI, 4 Mathematical abilities › 4.2 Performance on mathematical problem datasets (part 1 of 2), pp. 35–36."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["4 Mathematical abilities", "4.2 Performance on mathematical problem datasets"]
pages: [35, 36]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=35"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 35–36"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.2 Performance on mathematical problem datasets (part 1 of 2)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 4 Mathematical abilities › 4.2 Performance on mathematical problem datasets · pp. 35–36*

[p. 35]

We now conduct systematic experiments to compare the performance of GPT-4, ChatGPT and Minerva (stateof-the-art LLM for solving math questions) on two math data sets which are commonly used as benchmarks: GSM8K [CKB+21] and MATH [HBK+21]. GSM8K is an elementary school math data set that contains 8,000 questions and answers on topics such as arithmetic, fractions, geometry, and word problems. MATH is a high school math data set that contains 12,500 questions and answers on topics such as algebra, calculus, trigonometry, and probability. We also test the model on MMMLU-STEM data set, which contains around 2000 multiple choices (4 choices) questions covering high school and college STEM topics. These data sets highlight GPT-4’s ability to use the correct approach to solve high school-level math questions.

Important Disclaimer: As explained in the Introduction (see footnote 1 for example) our experiments were run on an early version of GPT-4. In particular all quantitative results will be different on the final version of GPT-4, although the general trends remain the same. We provide numbers here for illustration purpose only, the definitive benchmark results can be found in OpenAI’s technical report [Ope23].

Mitigating over-fitting. A potential concern for using benchmarks to evaluate the reasoning abilities of LLMs is that they might have memorized the questions or answers for the benchmark datasets during its pre-training, as those questions are potentially part of the dataset. To reduce the likelihood of this form of overfitting, we adopt the following strategies:

1. In the benchmarks, we tested GPT-4 by asking it to (1) write a template for the solution of the problem, (2) write down the steps first then write down the final answer. The templates are not available online, and detailed solutions for datasets such as MMMLU-STEM are also not online (only the answer is).

2. We pick one representative question from the data set where GPT-4 solves correctly and text-davinci-003 solves incorrectly. We alter the numbers in the question and see that GPT-4 is consistently correct and text-davinci-003 is consistently wrong.

3. We also crafted several new questions, carefully checking that these questions or close variants do not appear online. It appears that GPT-4 demonstrates the same performance on those questions.

[p. 36]

GPT-4 Generating Template
Prompt: Andy harvests all the tomatoes from 18 plants that have 7 tomatoes each. If he dries half the
tomatoes and turns a third of the remainder into marinara sauce, how many tomatoes are left?
Can you generate a template solution for the problem without numbers?
Using symbols, the template solution could look something like this:
- Let P be the number of plants and T be the number of tomatoes per plant. Then the total number of
tomatoes harvested is P x T.
- Let D be the number of tomatoes that are dried. Then D = (P x T) / 2.
- Let M be the number of tomatoes that are turned into marinara sauce. Then M = ((P x T) - D) / 3.
- Let L be the number of tomatoes that are left. Then L = (P x T) - D - M.
· · ·
GPT-4 memorization test by alternating the numbers
Prompt: If a degree 3 polynomial satisifies p(x) = 0 for x = -3, 8, 5 and p(1) = 10, what is |p(0)|?

Figure 4.2: One way to test whether GPT-4 memorizes the exact statement of the original problem is to vary the values of x and p(1) in the input. We randomly select three values of x from the set {−10, −9, · · · , −2} ∪ {2, 3, · · · , 10} and one value of p(1) from the set {−10, −9, · · · , −1} ∪ {1, 2, · · · , 10}, and use them to construct new inputs. We compare the accuracy of GPT-4 and text-davinci-003 on these inputs. The results show that GPT-4 achieves an accuracy of 75.2%, while text-davinci-003 only has an accuracy of 0.2%. This suggests that GPT-4 does not rely on memorizing the exact problem statement but on applying a general solution method. While it is possible that GPT-4 memorizes the solution template, this is not necessarily a flaw, as it is also a common way of solving math problems for humans.

For the benchmark datasets, we evaluated the models on their single model accuracy, which is the percentage of questions that they answered correctly in one try. The results are shown in the following table:

| Model | GSM8K | MATH | MMMLU-STEM |
| --- | --- | --- | --- |
| text-davinci-003 | 61.3% | 23.5% | 54.2% |
| Minerva | 58.8% | 33.6% | 63.9% |
| GPT-4 | 87.1% | 42.5% | 82.7% |

Table 3: Accuracy of different models on math data sets

## Links

- Topic: [Chain-of-thought (CoT) prompting](/topics/chain-of-thought-prompting.md)
- Topic: [Mathematical reasoning](/topics/mathematical-reasoning.md)
- Topic: [MMLU](/topics/mmlu.md)
- Continues in: [4.2 Performance on mathematical problem datasets (part 2)](/papers/sparks-of-agi/4-2-performance-on-mathematical-problem-datasets-part-2.md)
- Parent section: [4 Mathematical abilities](/papers/sparks-of-agi/4-mathematical-abilities.md)
- Previous section: [4.1.3 Analysis of the limitations highlighted by conversation](/papers/sparks-of-agi/4-1-3-analysis-of-the-limitations-highlighted-by-conver-part-2.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)
