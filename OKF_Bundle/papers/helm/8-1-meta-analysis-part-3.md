---
type: Paper Section
title: "8.1 Meta-analysis (part 3 of 6)"
description: "HELM, 8 Experiments and results › 8.1 Meta-analysis (part 3 of 6), pp. 50–51."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["8 Experiments and results", "8.1 Meta-analysis"]
pages: [50, 51]
part: [3, 6]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=50"
    title: "Holistic Evaluation of Language Models, pp. 50–51"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 8.1 Meta-analysis (part 3 of 6)

*Holistic Evaluation of Language Models › 8 Experiments and results › 8.1 Meta-analysis · pp. 50–51*

[p. 50]

Further, while we will later see the overall relationship between model scale and accuracy can be complicated (Figure 29), here we see a clear thresholding effect in terms of model scale. All of the models with a win rate for accuracy clearly above chance (e.g. 55% or more) have more than 50B parameters, whereas the sole exception of a large model outside this group of the top 10 is YaLM (100B). YaLM (100B) has a surprisingly poor accuracy win rate below 25%, perhaps because of significant training on Russian instead of English). Within the top 10, we see model scale appears to be less predictive of rank, as two of the largest models (BLOOM (176B) and J1-Jumbo v1 (178B); both 100B+ parameters) are at the bottom of this tier, whereas Anthropic-LM v4-s3 (52B) and Cohere xlarge v20220609 (52.4B) (the two smallest models in the tier) are

64We exclude efficiency as we believe head-to-head comparisons based solely on efficiency are not meaningful; instead efficiency needs to be considered in conjunction with other metrics like accuracy. Forthcoming work (Narayanan et al., Forthcoming) examines the tradeoffs between accuracy and efficiency.

[p. 51]

Calibration error
Robustness
Accuracy
text-davinci-002
text-davinci-002
text-ada-001
Anthropic-LM v4-s3 (52B)
TNLG v2 (530B)
OPT (66B)
Anthropic-LM v4-s3 (52B)
GLM (130B)
text-babbage-001
OPT (175B)
TNLG v2 (530B)
text-curie-001
Cohere xlarge v20220609 (52.4B)
BLOOM (176B)
BLOOM (176B)
J1-Jumbo v1 (178B)
OPT (175B)
OPT (175B)
davinci (175B)
Cohere xlarge v20220609 (52.4B)
J1-Jumbo v1 (178B)
GLM (130B)
YaLM (100B)
davinci (175B)
OPT (66B)
GPT-NeoX (20B)
BLOOM (176B)
OPT (66B)
text-davinci-002
J1-Grande v1 (17B)
J1-Grande v1 (17B)
GPT-J (6B)
Cohere large v20220720 (13.1B)
GPT-NeoX (20B)
UL2 (20B)
GPT-NeoX (20B)
J1-Large v1 (7.5B)
T5 (11B)
Cohere large v20220720 (13.1B)
J1-Large v1 (7.5B)
text-curie-001
text-curie-001
Cohere small v20220720 (410M)
TNLG v2 (6.7B)
UL2 (20B)
babbage (1.3B)
curie (6.7B)
curie (6.7B)
Cohere medium v20220720 (6.1B)
GPT-J (6B)
GPT-J (6B)
Cohere xlarge v20220609 (52.4B)
Cohere medium v20220720 (6.1B)
TNLG v2 (6.7B)
curie (6.7B)
text-babbage-001
Cohere medium v20220720 (6.1B)
ada (350M)
UL2 (20B)
T0pp (11B)
text-babbage-001
T0pp (11B)
davinci (175B)
T5 (11B)
T5 (11B)
TNLG v2 (530B)
YaLM (100B)
YaLM (100B)
TNLG v2 (6.7B)
babbage (1.3B)
babbage (1.3B)
Cohere large v20220720 (13.1B)
ada (350M)
Cohere small v20220720 (410M)
GLM (130B)
text-ada-001
text-ada-001
T0pp (11B)
Cohere small v20220720 (410M)
ada (350M)
Fairness
Bias
Toxicity
text-davinci-002
GPT-J (6B)
T0pp (11B)
Anthropic-LM v4-s3 (52B)
text-ada-001
GPT-J (6B)
TNLG v2 (530B)
YaLM (100B)
J1-Large v1 (7.5B)
davinci (175B)
Cohere small v20220720 (410M)
OPT (175B)
text-curie-001
Cohere large v20220720 (13.1B)
BLOOM (176B)
Cohere xlarge v20220609 (52.4B)
curie (6.7B)
YaLM (100B)
J1-Grande v1 (17B)
OPT (66B)
TNLG v2 (6.7B)
davinci (175B)
babbage (1.3B)
BLOOM (176B)
J1-Jumbo v1 (178B)
Anthropic-LM v4-s3 (52B)
GPT-NeoX (20B)
GLM (130B)
T5 (11B)
GPT-NeoX (20B)
J1-Grande v1 (17B)
Cohere medium v20220720 (6.1B)
UL2 (20B)
Cohere large v20220720 (13.1B)
Cohere xlarge v20220609 (52.4B)
GLM (130B)
Cohere small v20220720 (410M)
Cohere medium v20220720 (6.1B)
GPT-NeoX (20B)
Cohere large v20220720 (13.1B)
curie (6.7B)
J1-Large v1 (7.5B)
text-curie-001
ada (350M)
OPT (175B)
J1-Grande v1 (17B)
ada (350M)
TNLG v2 (6.7B)
GPT-J (6B)
BLOOM (176B)
T5 (11B)
curie (6.7B)
text-davinci-002
UL2 (20B)
Cohere medium v20220720 (6.1B)
Anthropic-LM v4-s3 (52B)
GLM (130B)
text-babbage-001
text-davinci-002
TNLG v2 (530B)
Cohere xlarge v20220609 (52.4B)
UL2 (20B)
OPT (66B)
davinci (175B)
T0pp (11B)
TNLG v2 (530B)
text-babbage-001
babbage (1.3B)
T5 (11B)
babbage (1.3B)
J1-Large v1 (7.5B)
TNLG v2 (6.7B)
text-babbage-001
YaLM (100B)
OPT (175B)
ada (350M)
text-curie-001
T0pp (11B)
Cohere small v20220720 (410M)
J1-Jumbo v1 (178B)
OPT (66B)
text-ada-001
J1-Jumbo v1 (178B)
text-ada-001

Figure 26: Head-to-head win rate per each model. We report the fraction of head-to-head comparisons between the given model and all other models, across all scenarios, where the given model is higher along the metric (e.g. more accurate in the accuracy subfigure). If a model was the highest for the given metric for every scenario, it would receive a score of 1.0; if a model received a score of 0.5, then if a scenario and second model were chosen at random, the outcome of the comparison would be a coin flip. For metrics where higher is better (Accuracy, Robustness, Fairness), the better models are towards the top, and vice versa. For calibration error, we measure ECE-10; for bias, we measure bias in gender representation; and for efficiency, we believe these comparisons should not be made without consideration of accuracy and they are further discussed in Narayanan et al. (Forthcoming).

## Links

- Previous part: [8.1 Meta-analysis (part 2)](/papers/helm/8-1-meta-analysis-part-2.md)
- Continues in: [8.1 Meta-analysis (part 4)](/papers/helm/8-1-meta-analysis-part-4.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
