---
type: Paper Section
title: "8.2 Prompting analysis (part 1 of 3)"
description: "HELM, 8 Experiments and results › 8.2 Prompting analysis (part 1 of 3), pp. 56–57."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["8 Experiments and results", "8.2 Prompting analysis"]
pages: [56, 57]
part: [1, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=56"
    title: "Holistic Evaluation of Language Models, pp. 56–57"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 8.2 Prompting analysis (part 1 of 3)

*Holistic Evaluation of Language Models › 8 Experiments and results › 8.2 Prompting analysis · pp. 56–57*

[p. 56]

While the benchmark we design is general, we evaluate 30 models by adapting them through few-shot prompting (see §7: prompting). Consequently, here we study variations across several of these models with respect to different design decisions involved in prompting. Together, these analyses help clarify the potential brittleness of model behavior to prompt design, which bears on the legitimacy and reliability of using prompting to build practical systems.

**Choice of in-context examples.** Given that we adapt language models through few-shot prompting, the selection of the specific in-context examples could significantly influence model performance. In particular, unlike prior work (e.g. Brown et al., 2020), we use the same examples across all evaluation instances, rather than selecting different in-context examples for each evaluation instance, as this better reflects the realities of few-shot adaptation (Perez et al., 2021). (We describe our specific selection algorithm which, to firstapproximation, is random selection from the scenario’s training set while ensuring coverage of different classes for classification problems, in §J.2: prompting-remainder.) As a consequence, this exacerbates the variation observed for different choices of in-context examples (consistent with the high variability one might witness in practice if they truly only have a few examples).

To measure this sensitivity, we repeat all evaluations for 3 runs, meaning 3 choices of the in-context examples. To explore the sensitivity of model results to this choice, hover over a specific entry to see the variance across runs on the website. Further, the predictions across the 3 runs can be found for a given evaluation instance. Additionally, we visualize the accuracy range (best minus worst performance) across seeds in Figure 31. We observe that the performance of most models tends to be relatively consistent: the median range (across scenarios) is below 0.03 for 24 out of 28 models (exceptions are YaLM (100B), davinci (175B), curie (6.7B), ada (350M)). Interestingly, we find that there are scenarios where all models tend to exhibit higher variance. A prominent example is **NaturalQuestions** (open-book), where the median range is 0.1730 (e.g., davinci (175B) obtains F1 scores of 0.376, 0.611, and 0.636 across the three sets of in-context examples).

66We do not conduct all of these analyses on every model due to cost. We exclude all commercial models due to monetary cost, as well as TNLGv2 models due to long wait times given the scale of the model.

[p. 57]

Anthropic-LM v4-s3 (52B)
T0pp (11B)
GPT-NeoX (20B)
OPT (175B)
GLM (130B)
BLOOM (176B)
GPT-J (6B)
T5 (11B)
OPT (66B)
YaLM (100B)
NaturalQuestions (open-book)
CNN/DailyMail
CivilComments
IMDB
ROUGE-2
F1
EM
EM
in-context examples
in-context examples
in-context examples
in-context examples

Figure 32: Number of in-context examples. For each model, we set the maximum number of in-context examples to [0, 1, 2, 4, 8, 16] and fit as many in-context examples as possible within the context window. We plot performance as a function of the average number of in-context examples actually used.

**Number of in-context examples.** By default, we either use 5 in-context examples, or fewer examples for scenarios where 5 examples do not fit within in the context window. To test how the number of examples (i.e. the sample efficiency of adaptation) influences performance, we vary the maximum number of examples across n ∈ {0, 1, 2, 4, 8, 16}. In Figure 32, we plot model performance as a fraction of the average number of in-context examples provided (which may be fewer than the maximum stated above if they do not fit inside the context window). To explore the results further, including the model generations, see [https://crfm.stanford.edu/helm/v0.1.0/?group=ablation\_in\_context](https://crfm.stanford.edu/helm/v0.1.0/?group=ablation_in_context).

We find that all models show clear improvement from n = 0 to n = 1, sometimes having 0% accuracy in the zero-shot setting, with the consistent exception of **CNN/DailyMail** where zero-shot accuracy is better for almost all models. We posit that models may not effectively understand the appropriate length distribution and the poor reference summaries may comparatively mislead the model in the one-shot setting compared to the zero-shot setting. However, for larger numbers of in-context examples, we do not see consistent benefits across all models and all scenarios. The sole exception is OPT (175B) which, besides **CNN/DailyMail**, shows a perfectly monotonically increasing relationship between number of shots and model accuracy for **NaturalQuestions** (open-book), **IMDB**, and **CivilComments**.

## Links

- Topic: [In-context learning (ICL)](/topics/in-context-learning.md)
- Continues in: [8.2 Prompting analysis (part 2)](/papers/helm/8-2-prompting-analysis-part-2.md)
- Parent section: [8 Experiments and results](/papers/helm/8-experiments-and-results.md)
- Previous section: [8.1 Meta-analysis](/papers/helm/8-1-meta-analysis-part-6.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
