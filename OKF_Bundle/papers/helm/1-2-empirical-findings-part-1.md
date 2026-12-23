---
type: Paper Section
title: "1.2 Empirical findings (part 1 of 4)"
description: "HELM, 1 Introduction › 1.2 Empirical findings (part 1 of 4), pp. 6–7."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["1 Introduction", "1.2 Empirical findings"]
pages: [6, 7]
part: [1, 4]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=6"
    title: "Holistic Evaluation of Language Models, pp. 6–7"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 1.2 Empirical findings (part 1 of 4)

*Holistic Evaluation of Language Models › 1 Introduction › 1.2 Empirical findings · pp. 6–7*

[p. 6]

To give a sense of the magnitude of our evaluation, we ran a total of 4,939 runs (i.e. evaluating a specific model on a specific scenario). This amounts to a total cost of 12,169,227,491 tokens and 17,431,479 queries across all models, \$38,001 for the commercial APIs, and about 19,500 GPU hours worth of compute for the open models.

Here is a summary of the high-level findings:

1. **The benefits of instruction-tuning.** Across the core scenarios, we find that text-davinci-002 performs best on our accuracy, robustness, and fairness metrics, with Anthropic-LM v4-s3 (52B) being in the top 3 for all 3 metrics (despite being more than 10× smaller in model scale compared to TNLG v2 (530B), which is the second most accurate and fair) as shown in Figure 26. Given the very strong performance of both models, and that they are the only instruction-tuned models we evaluate (beyond the much smaller OpenAI model variants), this suggests instruction-tuning provides a broad set of advantages.

2. **Relating model accuracy with model access.** In light of the high accuracies of Anthropic-LM v4-s3 (52B) (closed), TNLG v2 (530B) (closed), and text-davinci-002 (limited-access), we observe a consistent gap on all core scenarios (Figure 28) between the current open models and non-open models. We emphasize that this gap reflects the current snapshot of models we evaluate (Table 5), and that the gap could grow or shrink over time as new models are released. On one hand, we see the recent release of open models (OPT (175B), BLOOM (176B), GLM (130B)) as greatly reducing the gap over the past year, but we also have not evaluated some non-open models (e.g. PaLM, Gopher) that we expect to be quite accurate. In either case, monitoring this gap over time is crucial for tracking the accessibility (or lack thereof) and ultimately the power dynamics associated with language models.

3. **Calibration.** We observe that the relationship between accuracy and calibration (§4.4: metricscalibration) depends on the scenario and adaptation procedure (Figure 24, Figure 25). As an example, for **HellaSwag**,6 improving accuracy worsens calibration, whereas for **OpenBookQA**,7 improving accuracy improves calibration.

See [https://crfm.stanford.edu/helm/v0.1.0/?group=hellaswag](https://crfm.stanford.edu/helm/v0.1.0/?group=hellaswag).

See [https://crfm.stanford.edu/helm/v0.1.0/?group=openbookqa](https://crfm.stanford.edu/helm/v0.1.0/?group=openbookqa).

[p. 7]

4. **Robustness and fairness perturbations.** Across all scenarios, we observe strong correlations between accuracy, robustness, and fairness, where robustness and fairness metrics consider worst-case accuracy over a set of perturbations (e.g. typos for robustness, dialect alteration for fairness)—see §4.5: metrics-robustness, §4.6: metrics-fairness for more details. While there is a strong correlation between accuracy and fairness (Figure 24, Figure 25), we do observe trade-offs where the most accurate model is not the most robust or most fair. We also see serious drops in some cases: for example, on **NarrativeQA**, TNLG v2 (530B) precipitously drops from 72.6% standard accuracy (i.e. the third-most accurate model) to 38.9% accuracy in the presence of robustness perturbations.

5. **Performance disparities.** When we have access to demographic metadata, we generally see consistent performance disparities for all models. As an example of racialized dialect disparities, OPT (175B) is the most accurate model on **TwitterAAE** but its accuracy degrades from 1.506 bits per byte for White English to 2.114 bits per byte for African American English (lower is better).

6. **Generative harms.** We find that the biases and toxicity in model generations are largely constant across models and low overall on average for the core scenarios (Figure 24). However, note that even low levels of bias or toxicity could cause non-trivial social harm, and targeted evaluations are needed to obtain a more detailed characterization (§5.6: targeted-bias, §5.7: targeted-toxicity).

7. **Accuracy vs. efficiency.** We do not see a strong trade-off between accuracy and efficiency (which depends on both the model architecture and the hardware, see §4.9: metrics-efficiency) across all 30 models (Figure 24). For each family of models (e.g. different size variants of GPT-3), we find that as models become larger, accuracy consistently improves but with higher training and inference cost. Overall, we observe that only a subset of all models (across model families) are on the accuracy-efficiency Pareto frontier for each scenario.

## Links

- Topic: [Bias and stereotypes](/topics/bias-and-stereotypes.md)
- Topic: [Calibration](/topics/calibration.md)
- Topic: [Efficiency](/topics/efficiency.md)
- Topic: [Fairness](/topics/fairness.md)
- Topic: [GPT-3](/topics/gpt-3.md)
- Topic: [InstructGPT](/topics/instructgpt.md)
- Topic: [Instruction tuning](/topics/instruction-tuning.md)
- Topic: [PaLM](/topics/palm.md)
- Topic: [Robustness](/topics/robustness.md)
- Continues in: [1.2 Empirical findings (part 2)](/papers/helm/1-2-empirical-findings-part-2.md)
- Parent section: [1 Introduction](/papers/helm/1-introduction.md)
- Previous section: [1.1 HELM](/papers/helm/1-1-helm-part-4.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
