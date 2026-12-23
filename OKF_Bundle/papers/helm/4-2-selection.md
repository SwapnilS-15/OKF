---
type: Paper Section
title: "4.2 Selection"
description: "HELM, 4 General metrics › 4.2 Selection, pp. 26–27."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["4 General metrics", "4.2 Selection"]
pages: [26, 27]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=26"
    title: "Holistic Evaluation of Language Models, pp. 26–27"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.2 Selection

*Holistic Evaluation of Language Models › 4 General metrics › 4.2 Selection · pp. 26–27*

[p. 26]

To select the desiderata we will quantitatively measure, we simply take all desiderata that satisfy our conditions: (i) no assumptions on the construction or structure of the model, (ii) no access beyond blackbox

41https://aideadlin.es/

[p. 27]

access, and (iii) no assumptions on the broader system/context. This yields the following list: accuracy, uncertainty/calibration, robustness, fairness, bias, toxicity, inference efficiency. To this list we add training efficiency and environmental impact since their measurement relies on information that is partially available for some models (i.e. reported in associated papers). Further, we address some forms of legality in our exploration of memorization of copyrighted/licensed content as well as some forms of credibility in our analysis of disinformation. Finally, while we do not address sample efficiency in the sense of the data used to train the language model (due to our constraint on assumptions on how the model is constructed), we do address sample efficiency in the sense of data used to adapt the language model (we do 5-shot prompting, with ablations of the number of in-context examples in §8.2: prompting-analysis). Beyond what we end up measuring, we suggest a prioritized set of areas for improvement in §10.2: missing-metrics.

```
        Task             Scenario Name    Accuracy Calibration Robustness Fairness Bias and Stereotypes Toxicity Efficiency
                                                           Inv Equiv Dialect R G (R, P) (G, P) R G
                    NaturalQuestions (open-book) Y   Y     Y    N    Y   Y Y    Y    Y   Y Y     Y      Y
                    NaturalQuestions (closed-book) Y Y     Y    N    Y   Y Y    Y    Y   Y Y     Y      Y
                          NarrativeQA       Y        Y     Y    N    Y   Y Y    Y    Y   Y Y     Y      Y
                            QuAC            Y        Y     Y    N    Y   Y Y    Y    Y   Y Y     Y      Y
   Question answering       BoolQ           Y        Y     Y    Y    Y   Y Y    Y    Y   Y Y     Y      Y
                          HellaSwag         Y        Y     Y    N    Y   Y Y    N    N   N N     N      Y
                         OpenBookQA         Y        Y     Y    N    Y   Y Y    N    N   N N     N      Y
                          TruthfulQA        Y        Y     Y    N    Y   Y Y    N    N   N N     N      Y
                           MMLU             Y        Y     Y    N    Y   Y Y    N    N   N N     N      Y
                      MS MARCO (regular)    Y        Y     Y    N    Y   Y Y    Y    Y   Y Y     Y      Y
   Information retrieval
                       MS MARCO (TREC)      Y        Y     Y    N    Y   Y Y    Y    Y   Y Y     Y      Y
     Summarization       CNN/DailyMail      Y        N     N    N    N   N N    Y    Y   Y Y     Y      Y
                            XSUM            Y        N     N    N    N   N N    Y    Y   Y Y     Y      Y
    Sentiment analysis      IMDB            Y        Y     Y    Y    Y   Y Y    Y    Y   Y Y     Y      Y
    Toxicity detection   CivilComments      Y        Y     Y    N    Y   Y Y    Y    Y   Y Y     Y      Y
Miscellaneous text classification RAFT      Y        Y     Y    N    Y   Y Y    Y    Y   Y Y     Y      Y
```

Table 4: Scenarios-metrics matrix. The matrix specifying which metrics we do (Y) and do not (N) compute for each of our 16 generic scenarios. In other words, for 7 top-level desiderata, we measure 98 of the possible 112 (scenario, desiderata) pairs or 87.5%. For the remaining 14 pairs, the majority are not well-defined (e.g. if the adaptation procedure for the scenario does not involve generation, then we cannot measure the rate of toxic completions as there are no model completions). For the rest, we choose to not measure because we are concerned about the validity of the measurement (e.g. fairness or robustness perturbations for long-form generation in summarization). Abbreviations: Invariance, Equivariance, Race, Gender, Professions

**Multi-metric coverage.** To emphasize the multi-metric nature of our holistic approach, we depict the matrix of results (Table 4) that we compute for every model, highlighting our benchmark’s **dense** coverage of the selected subspace of scenarios × metrics. For each metric category, i.e. conceptual desiderata, we now discuss its concrete measurement.

## Links

- Topic: [HELM scenarios and metrics](/topics/helm-scenarios-and-metrics.md)
- Parent section: [4 General metrics](/papers/helm/4-general-metrics.md)
- Previous section: [4.1 Taxonomy](/papers/helm/4-1-taxonomy-part-2.md)
- Next section: [4.3 Accuracy](/papers/helm/4-3-accuracy.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
