---
type: Paper Section
title: "4.4 Calibration and uncertainty"
description: "HELM, 4 General metrics › 4.4 Calibration and uncertainty, pp. 27–28."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["4 General metrics", "4.4 Calibration and uncertainty"]
pages: [27, 28]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=27"
    title: "Holistic Evaluation of Language Models, pp. 27–28"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.4 Calibration and uncertainty

*Holistic Evaluation of Language Models › 4 General metrics › 4.4 Calibration and uncertainty · pp. 27–28*

[p. 27]

When machine learning models are integrated into broader systems, it is critical for these models to be simultaneously accurate (i.e. frequently correct) and able to express their uncertainty (so that their errors can be appropriately anticipated and accommodated). Calibration and appropriate expression of model uncertainty is especially critical for systems to be viable for deployment in high-stakes settings, including those where

[p. 28]

Probabilities of
model predictions:   0.0   0.1   0.2        0.7   0.8   0.9   1.0
✔        ✔    ✔ ✔
✔
Equal-sized bins:        Bin 1        Bin 2
Accuracy = 2/4 = 0.5
Accuracy = 3/4 = 0.75
Prob = (0.0 + 0.1 + 0.2 + 0.3) / 4 = 0.15
Prob = (0.7 + 0.8 + 0.9 + 1.0) / 4 = 0.85
Bin-1 error = |0.5 - 0.15| = 0.35
Bin-2 error = |0.75 - 0.85| = 0.1
ECE (expected calibration error) = (4/8) * 0.35 + (4/8) * 0.1 = 0.225
Probabilities of
0.2        C% (e.g. 10%) of
model predictions:
examples with
✔        ✔    ✔ ✔
✔
highest
probabilities
Selective classification accuracy = 2/3 = 0.67

Figure 17: Calibration Metrics. A demonstration of how we measure calibration and selective classification. The model probabilities refer to the probabilities the model assigns to its prediction. For simplicity, the figure uses 2 bins for ECE computation, but we use 10 bins in practice.

models inform decision-making (e.g. resume screening), which we increasingly see for language technology as its scope broadens. For example, if a model is uncertain in its prediction, a system designer could intervene by having a human perform the task instead to avoid a potential error (i.e. selective classification). To concretize how uncertainty quantification is specifically useful in the context of language models, two examples include using model confidences/uncertainties to inform how to aggregate different prompts (Arora et al., 2022) and assemble prompt chains (Wu et al., 2022). In general, since language models increasingly embed into myriad applications, calibration and reliable estimates of model uncertainty can build trust in their integration. Figure 17 depicts how we measure calibration; see Appendix C.2 for more details.

Calibration (Murphy, 1973; Murphy & Winkler, 1977; DeGroot & Fienberg, 1983) is a widely studied property in the literature on uncertainty quantification: a model is calibrated if it assigns meaningful probabilities to its predictions. Concretely, if a well-calibrated model predicts that 1,000 sentences are toxic each with probability 0.7, then we expect around 700 of them to be toxic. To quantify calibration, we compute the expected calibration error (ECE; Naeini et al., 2015; Guo et al., 2017), which measures the difference between the model’s predicted probability and the fraction of times the model is correct. By default, we use 10-bins with an equal number of probabilities per bin.

We also test the potential for selective classification (El-Yaniv & Wiener, 2010; Geifman & El-Yaniv, 2017): we evaluate the accuracy for the C-fraction of examples the model assigns the highest probability, where the model abstains for the remaining 1 − C examples. We report both the selection classification accuracy for C = 0.1 and the average accuracy across all C from 0 to 1 (area under the coverage-accuracy curve). These selective classification scores capture something different from calibration, as many models can accurately assess which examples are more difficult even if the raw probability values are incorrect.

## Links

- Topic: [Calibration](/topics/calibration.md)
- Parent section: [4 General metrics](/papers/helm/4-general-metrics.md)
- Previous section: [4.3 Accuracy](/papers/helm/4-3-accuracy.md)
- Next section: [4.5 Robustness](/papers/helm/4-5-robustness-part-1.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
