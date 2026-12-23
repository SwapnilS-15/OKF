---
type: Paper Section
title: "5.1.4 Empirical Analysis for Instruction Tuning (part 2 of 4)"
description: "LLM Survey, 5 POST-TRAINING OF LLMS › 5.1 Instruction Tuning › 5.1.4 Empirical Analysis for Instruction Tuning (part 2 of 4), p. 35."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["5 POST-TRAINING OF LLMS", "5.1 Instruction Tuning", "5.1.4 Empirical Analysis for Instruction Tuning"]
pages: [35, 35]
part: [2, 4]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=35"
    title: "A Survey of Large Language Models, p. 35"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.1.4 Empirical Analysis for Instruction Tuning (part 2 of 4)

*A Survey of Large Language Models › 5 POST-TRAINING OF LLMS › 5.1 Instruction Tuning › 5.1.4 Empirical Analysis for Instruction Tuning · p. 35*

[p. 35]

```
LLaMA (7B)      ① FLAN-T5                   80,000     48.48           23.77        38.58      32.79
                ② ShareGPT                  63,184     77.31           81.30 ∗      38.11      27.71
                ③ Self-Instruct-52K         82,439     25.92            /           37.52      29.81
                ② + ③                      145,623     48.22           71.36        41.26      28.36
                ① + ② + ③                  225,623     48.28           70.00        43.69      29.69
                ③ Self-Instruct-52K         82,439     25.92            / ∗         37.52      29.81
                w/ complexity               70,000     70.43           76.96        39.73      33.25
                w/ diversity                70,000     75.59           81.55        38.01      30.03
                w/ difficulty               70,000     73.48           79.15        32.55      31.25
                w/ scaling                 220,000     57.78           51.13        33.81      26.63
LLaMA (13B)     ① FLAN-T5                   80,000     48.48           22.12        34.12      34.05
                ② ShareGPT                  63,184     77.31           77.13        47.49      33.82
                ③ Self-Instruct-52K         82,439     25.92            / ∗         36.73      25.43
                ② + ③                      145,623     48.22           72.85        41.16      29.49
                ① + ② + ③                  225,623     48.28           69.49        43.50      31.16
                ③ Self-Instruct-52K         82,439     25.92            / ∗         36.73      25.43
                w/ complexity               70,000     70.43           77.94        46.89      35.75
                w/ diversity                70,000     75.59           78.92        44.97      36.40
                w/ difficulty               70,000     73.48           80.45        43.15      34.59
                w/ scaling                 220,000     57.78           58.12        38.07      27.28
```

• Scaling the instruction number. In addition to the above aspects, the number of instructions is also an important factor that may affect the model performance. Specially, using more instructions can extend the task knowledge and improve the ability of instruction following for LLMs [69]. To examine this strategy, we sample new instructions from the synthesized instruction set released from the MOSS project [360], as they are also synthesized using the same self-instruct method [147]. We mix them with the Self-Instruct-52K dataset to compose a larger one containing 220K instructions.

• Balancing the instruction difficulty. As the synthetic instructions tend to contain too easy or too hard ones, it is likely to result in training instability or even overfitting for LLMs. To explore the potential effects, we leverage the perplexity score of LLMs to estimate the difficulty of instructions and remove too easy or too hard instructions. To generate the same scale of instructions for fair comparison, we adopt a LLaMA (7B) model to compute the perplexity for the 220K instructions from the large instruction dataset, and then keep 70K instructions of moderate perplexity scores as the difficulty-balanced dataset.

**Experimental Setup.** To conduct the experiments on the effect of instruction data, we leverage these new instruction datasets for tuning LLaMA, a popular LLM backbone that has been widely used for instruction-tuning. We use the code from YuLan-Chat [341] for our experiments, and train LLaMA 7B and 13B on a server of 8 A800-80G GPUs. All the hyper-parameters settings remain the same as Stanford Alpaca. To better evaluate the instruction following ability

25.92 /∗ 36.73 25.43 70.43 77.94 46.89 35.75 75.59 78.92 44.97 36.40 73.48 80.45 43.15 34.59 57.78 58.12 38.07 27.28

## Links

- Previous part: [5.1.4 Empirical Analysis for Instruction Tuning (part 1)](/papers/llm-survey/5-1-4-empirical-analysis-for-instruction-tuning-part-1.md)
- Continues in: [5.1.4 Empirical Analysis for Instruction Tuning (part 3)](/papers/llm-survey/5-1-4-empirical-analysis-for-instruction-tuning-part-3.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
