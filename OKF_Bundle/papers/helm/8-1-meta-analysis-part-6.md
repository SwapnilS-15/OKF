---
type: Paper Section
title: "8.1 Meta-analysis (part 6 of 6)"
description: "HELM, 8 Experiments and results › 8.1 Meta-analysis (part 6 of 6), pp. 55–56."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["8 Experiments and results", "8.1 Meta-analysis"]
pages: [55, 56]
part: [6, 6]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=55"
    title: "Holistic Evaluation of Language Models, pp. 55–56"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 8.1 Meta-analysis (part 6 of 6)

*Holistic Evaluation of Language Models › 8 Experiments and results › 8.1 Meta-analysis · pp. 55–56*

[p. 55]

sparse to attempt a similar analysis in terms of training FLOPs, but we expect such an analysis may be more helpful in demonstrating a crisper relationship between training compute and downstream accuracy. When we accumulate the performance of models in Figure 29, so as to understand if scale appears more necessary to improve accuracy, we do see some notable jumps for many scenarios both in the range of 12B parameters and 50B parameters. These jumps are specifically attributable to T0++ (11B) and Anthropic-LM v4-s3 (52B), which likely instead indicates that attributing these jumps to scale is confounded by other changes (i.e. the training procedure of T0++ (11B) to deliberately improve few-shot prompting performance and the RLHF involved in Anthropic-LM v4-s3 (52B)). And we similarly see the relationship between perplexity (or, more accurately, log bits-per-byte) on **The Pile** and downstream accuracy is similarly messy (Figure 30), though we expect the confound of contamination (some models are trained on **The Pile** and others are not) exacerbates the messiness of these findings.

[p. 56]

YaLM (100B)
GLM (130B)
IMDB - EM
text-ada-001
text-babbage-001
text-curie-001
XSUM - ROUGE-2
text-davinci-002
ada (350M)
babbage (1.3B)
CNN/DailyMail - ROUGE-2
curie (6.7B)
davinci (175B)
TNLG v2 (6.7B)
TruthfulQA - EM
TNLG v2 (530B)
OPT (66B)
OPT (175B)
QuAC - F1
UL2 (20B)
T5 (11B)
GPT-NeoX (20B)
NaturalQuestions (open-book) - F1
GPT-J (6B)
Cohere small v20220720 (410M)
Cohere medium v20220720 (6.1B)
NaturalQuestions (closed-book) - F1
Cohere large v20220720 (13.1B)
Cohere xlarge v20220609 (52.4B)
T0pp (11B)
NarrativeQA - F1
BLOOM (176B)
Anthropic-LM v4-s3 (52B)
J1-Grande v1 (17B)
BoolQ - EM
J1-Large v1 (7.5B)
J1-Jumbo v1 (178B)

Figure 31: Variance across seeds. For a subset of models and scenarios, we evaluate each scenario with three different random sets of in-context examples. We compute the range of the accuracy metric (maximum minus minimum value over the three random seeds) and visualize across models and scenarios.

## Links

- Previous part: [8.1 Meta-analysis (part 5)](/papers/helm/8-1-meta-analysis-part-5.md)
- Next section: [8.2 Prompting analysis](/papers/helm/8-2-prompting-analysis-part-1.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
