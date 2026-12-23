---
type: Paper Section
title: "7 Adaptation via prompting (part 1 of 2)"
description: "HELM, 7 Adaptation via prompting (part 1 of 2), pp. 45–46."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["7 Adaptation via prompting"]
pages: [45, 46]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=45"
    title: "Holistic Evaluation of Language Models, pp. 45–46"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 7 Adaptation via prompting (part 1 of 2)

*Holistic Evaluation of Language Models › 7 Adaptation via prompting · pp. 45–46*

[p. 45]

Adaptation transforms a raw language model into a system that makes predictions on test instances. In short, we use prompting as our adaptation method with 5 in-context examples (when in-context examples are included) as depicted in Figure 23. However, many lower-level details must be specified to fully define the adaptation procedure: we discuss important conceptual details here and defer the remainder to Appendix J. Table 7 provides example scenarios along with the full set of adaptation parameters.

60See [https://huggingface.co/spaces/bigscience-data/roots-search](https://huggingface.co/spaces/bigscience-data/roots-search).

[p. 46]

{instructions} The following are multiple choice questions (with
answers) about anatomy.
{train input} Question: The pleura
{train reference} A. have no sensory innervation.
{train reference} B. are separated by a 2 mm space.
5x
{train reference} C. extend into the neck.
{train reference} D. are composed of respiratory epithelium.
{train output} Answer: C
{test input} Question: Which of the following terms describes the
body's ability to maintain its normal state?
{test reference} A. Anabolism
{test reference} B. Catabolism
{test reference} C. Tolerance
{test reference} D. Homeostasis
{test output} Answer:
Decoding parameters: temperature = 0, max tokens = 1, …

Figure 23: Prompt formatting. An example of how we structure and format the prompt for querying the language model.

```
                          Parameter                 Language Modeling   TruthfulQA           CNN/DailyMail
                          Instructions                    None             None       Summarize the given documents.
     Prompt format        Input prefix                    None           Question:              Document:
                          Reference prefix                None             None                    None
  §J.1: prompting-test
                          Output prefix                   None            Answer:               Summary: {
§J.2: prompting-remainder Instance prefix                 None             None                    None
                          Max training instances            0                5                      5
                          Temperature                       0                0                      0.3
  Decoding parameters     Max tokens                        0                5                     128
§J.3: decoding-parameters Stop sequence(s)                None               \n                     }
                          Num. outputs                      0                1                      1
  Evaluation parameters   Num. runs                         3                3                      3
                          Max evaluation instances        1000              1000                   1000
```

Table 7: Adaptation parameters. Example of the adaptation parameters specified for (i) language modeling scenarios, (ii) the TruthfulQA question answering scenario, and (iii) the CNN/DailyMail summarization scenario. We also include additional parameters required to fully specify evaluation (i.e. the number of evaluation instances and runs, which influence the statistical validity and reliability of the results), though they are not strictly part of the adaptation process.

**In-context examples.** Since we include 5 in-context examples, two core decisions are why we use this number of examples and how we select the examples. We follow Brown et al. (2020) in their choice of the number, testing in §8.2: prompting-analysis how the number of examples influences performance. To select examples, we sample examples to ensure class coverage (for classification coverage) in order of class frequency, so the 5 most frequent classes will be represented in-context. Critically, we choose to fix the in-context examples across all evaluation instances, in contrast to prior work (e.g. Brown et al., 2020), to more accurately perform few-shot evaluation (Perez et al., 2021). While more realistic, this also implies our model performance can be more sensitive to the random choice of in-context examples. Therefore, we re-run all experiments 3 times, only varying the randomness in in-context sample selection, to estimate this variance: in §8.2: prompting-analysis, we show results can be especially high variance for some scenarios.

**Prompt formatting.** Beyond the in-context examples and evaluation instance, there are many other mechanistic nuances involved in formatting the exact string that submitted to the language model. Prior work has extensively shown that the design of prompts matters (Le Scao & Rush, 2021; Liu et al., 2022b),

## Links

- Topic: [Adaptation and fine-tuning](/topics/adaptation-and-fine-tuning.md)
- Topic: [In-context learning (ICL)](/topics/in-context-learning.md)
- Topic: [MMLU](/topics/mmlu.md)
- Topic: [TruthfulQA](/topics/truthfulqa.md)
- Continues in: [7 Adaptation via prompting (part 2)](/papers/helm/7-adaptation-via-prompting-part-2.md)
- Previous section: [6 Models](/papers/helm/6-models-part-3.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
