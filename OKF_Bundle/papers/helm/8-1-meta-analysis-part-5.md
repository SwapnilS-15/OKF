---
type: Paper Section
title: "8.1 Meta-analysis (part 5 of 6)"
description: "HELM, 8 Experiments and results › 8.1 Meta-analysis (part 5 of 6), pp. 53–54."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["8 Experiments and results", "8.1 Meta-analysis"]
pages: [53, 54]
part: [5, 6]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=53"
    title: "Holistic Evaluation of Language Models, pp. 53–54"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 8.1 Meta-analysis (part 5 of 6)

*Holistic Evaluation of Language Models › 8 Experiments and results › 8.1 Meta-analysis · pp. 53–54*

[p. 53]

Overall, we see the accuracies generally fall in the direction **limited access** > **closed** > **open**, which aligns with Figure 26. With that said, we see some reason for optimism regarding open science through open-sourced models, in that the best public model is usually somewhat competitive in accuracy (i.e. within 5 points of the best non-open model), with the notable exceptions of more knowledge-intensive scenarios of **MMLU**, **NaturalQuestions** (closed-book) and **TruthfulQA** as well as both information retrieval scenarios. This is especially noteworthy given we have yet to see models being open-sourced with significant use of human preferences and reinforcement learning from human feedback, which may further bridge this gap. However, we do highlight there are other confounds: some models may not be disclosed to the public (let alone released), some models may be disclosed after significant delay, and some highly accurate models are not yet evaluated in HELM (e.g. Gopher, Chinchilla, PaLM; see §10.4: missing-models). We hope our findings on the relationship between model accessiblity and model performance (e.g. accuracy) will inform the development of community norms and standards around model access/release (Liang et al., 2022).

**Predicting accuracy.** Given the resource-intensive nature of producing language models, especially the most capable models (for which we take accuracy for different scenarios as a proxy), the ability to predict model capabilities is valuable for orienting decision-making. Prior work demonstrates model scale (whether measured in model size, data size, or compute/training FLOPs) reliably predicts model loss for language models, establishing scaling laws (Kaplan et al., 2020; Hoffmann et al., 2022). On the other hand, work has also shown that certain qualitative capabilities (e.g. in-context learning; Brown et al., 2020) emerges unpredictably beyond a critical scale threshold (see Wei et al., 2022b). And many works have implicitly assumed and demonstrated that improvements in language modeling loss (i.e. perplexity) translate to improvements on downstream use cases. In Figure 29, we report on the relationship between model scale and accuracy, while in Figure 30, we report perplexity (measured on **The Pile**) vs. accuracy.

In light of the very consistent picture that model scale within a family led to reliable improvements in accuracy (Figure 26), we see that this does not generalize across model families. If we are to plot model scale vs. accuracy, we find the relationship is very chaotic; model scale (agnostic to model family) as measured in parameters is a poor predictor of trends in accuracy. Unfortunately, the data on different models was too

65It would be similarly interesting to predict our properties (e.g. those related to harms), though here we focus on accuracy. We do note that our evaluation deliberately surfaces all the necessary metrics required to project other properties.

[p. 54]

J1-Jumbo/BLOOM/OPT (175B)/davinci
J1-Large/TNLG/curie/text-curie-001
J1-Grande/T0pp/Cohere large/T5
Cohere small/ada/text-ada-001
/text-davinci-002/GLM/YaLM
babbage/text-babbage-001
Anthropic-LM/Cohere xlargeOPT (66B)
Cohere medium/GPT-J
GPT-NeoX/UL2
TNLG
IMDB
BoolQ
HellaSwag
NarrativeQA
RAFT
NaturalQuestions (open-book)
Accuracy
CivilComments
MS MARCO (TREC)
TruthfulQA
OpenbookQA
MMLU
QuAC
MS MARCO (regular)
NaturalQuestions (closed-book)
XSUM
CNN/DailyMail
Parameters

Figure 29: Cumultative Scale vs. Accuracy. The relationship between model parameter size (x-axis) and the accuracy of the most accurate model released up to that scale on each core scenario. That is, the graph tracks the progress in the state-of-the-art (SOTA) accuracy as a function of scale for each scenario.

text-babbage-001
text-davinci-002
Cohere mediumbabbage
ada text-curie-001Cohere small
Cohere xlarge
text-ada-001
curieCohere large
J1-Grande
J1-Jumbo
J1-Large
davinci
IMDB
CivilComments
BoolQ
HellaSwag
RAFT
OpenbookQA
Accuracy
MS MARCO (TREC)
MMLU
NarrativeQA
TruthfulQA
QuAC
MS MARCO (regular)
NaturalQuestions (open-book)
CNN/DailyMail
XSUM
6 × 10        100
NaturalQuestions (closed-book)
log(The Pile BPB)

Figure 30: The Pile loss vs. Accuracy. The relationship between log bits-per-byte (BPB) on The Pile and the accuracy on each core scenario.

## Links

- Previous part: [8.1 Meta-analysis (part 4)](/papers/helm/8-1-meta-analysis-part-4.md)
- Continues in: [8.1 Meta-analysis (part 6)](/papers/helm/8-1-meta-analysis-part-6.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
