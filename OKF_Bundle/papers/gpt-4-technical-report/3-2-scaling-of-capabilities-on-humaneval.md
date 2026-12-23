---
type: Paper Section
title: "3.2 Scaling of Capabilities on HumanEval"
description: "GPT-4 Technical Report, 3 Predictable Scaling › 3.2 Scaling of Capabilities on HumanEval, pp. 2–4."
tags: [gpt-4-technical-report]
paper: "GPT-4 Technical Report"
section_path: ["3 Predictable Scaling", "3.2 Scaling of Capabilities on HumanEval"]
pages: [2, 4]
sources:
  - id: pdf
    resource: "../../../data/raw/GPT-4.pdf#page=2"
    title: "GPT-4 Technical Report, pp. 2–4"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 3.2 Scaling of Capabilities on HumanEval

*GPT-4 Technical Report › 3 Predictable Scaling › 3.2 Scaling of Capabilities on HumanEval · pp. 2–4*

[p. 2]

Having a sense of the capabilities of a model before training can improve decisions around alignment, safety, and deployment. In addition to predicting final loss, we developed methodology to predict more interpretable metrics of capability. One such metric is pass rate on the HumanEval dataset [43], which measures the ability to synthesize Python functions of varying complexity. We successfully predicted the pass rate on a subset of the HumanEval dataset by extrapolating from models trained with at most 1, 000× less compute (Figure 2).

For an individual problem in HumanEval, performance may occasionally worsen with scale. Despite these challenges, we find an approximate power law relationship −EP [log(pass\_rate(C))] = α∗C− In addition to the accompanying system card, OpenAI will soon publish additional thoughts on the social and economic implications of AI systems, including the need for effective regulation.

[p. 3]

OpenAI codebase next word prediction
Bits per word
Observed
Prediction
gpt-4
100p        10n        1µ        100µ        0.01        1
Compute

Figure 1. Performance of GPT-4 and smaller models. The metric is final loss on a dataset derived from our internal codebase. This is a convenient, large dataset of code tokens which is not contained in the training set. We chose to look at loss because it tends to be less noisy than other measures across different amounts of training compute. A power law fit to the smaller models (excluding GPT-4) is shown as the dotted line; this fit accurately predicts GPT-4’s final loss. The x-axis is training compute normalized so that GPT-4 is 1.

Capability prediction on 23 coding problems
– Mean Log Pass Rate
Observed
Prediction
gpt-4
1µ        10µ        100µ        0.001        0.01        0.1        1
Compute

Figure 2. Performance of GPT-4 and smaller models. The metric is mean log pass rate on a subset of the HumanEval dataset. A power law fit to the smaller models (excluding GPT-4) is shown as the dotted line; this fit accurately predicts GPT-4’s performance. The x-axis is training compute normalized so that GPT-4 is 1.

[p. 4]

where k and α are positive constants, and P is a subset of problems in the dataset. We hypothesize that this relationship holds for all problems in this dataset. In practice, very low pass rates are difficult or impossible to estimate, so we restrict to problems P and models M such that given some large sample budget, every problem is solved at least once by every model.

We registered predictions for GPT-4’s performance on HumanEval before training completed, using only information available prior to training. All but the 15 hardest HumanEval problems were split into 6 difficulty buckets based on the performance of smaller models. The results on the 3 easiest bucket are shown in Figure 2, showing that the resulting predictions were very accurate for this subset of HumanEval problems where we can accurately estimate log(pass\_rate) for several smaller models. Predictions on the other five buckets performed almost as well, the main exception being GPT-4 underperforming our predictions on the easiest bucket.

Certain capabilities remain hard to predict. For example, the Inverse Scaling Prize [44] proposed several tasks for which model performance decreases as a function of scale. Similarly to a recent result by Wei et al. [45], we find that GPT-4 reverses this trend, as shown on one of the tasks called Hindsight Neglect [46] in Figure 3.

Inverse scaling prize, hindsight neglect
Accuracy
ada       babbage       curie        gpt-3.5       gpt-4
Model

Figure 3. Performance of GPT-4 and smaller models on the Hindsight Neglect task. Accuracy is shown on the y-axis, higher is better. ada, babbage, and curie refer to models available via the OpenAI API [47].

We believe that accurately predicting future capabilities is important for safety. Going forward we plan to refine these methods and register performance predictions across various capabilities before large model training begins, and we hope this becomes a common goal in the field.

## Links

- Topic: [Code generation](/topics/code-generation.md)
- Topic: [Emergent abilities](/topics/emergent-abilities.md)
- Topic: [HumanEval](/topics/humaneval.md)
- Topic: [Predictable scaling](/topics/predictable-scaling.md)
- Parent section: [3 Predictable Scaling](/papers/gpt-4-technical-report/3-predictable-scaling.md)
- Previous section: [3.1 Loss Prediction](/papers/gpt-4-technical-report/3-1-loss-prediction.md)
- Next section: [4 Capabilities](/papers/gpt-4-technical-report/4-capabilities-part-1.md)
- Paper overview: [GPT-4 Technical Report](/papers/gpt-4-technical-report/overview.md)
