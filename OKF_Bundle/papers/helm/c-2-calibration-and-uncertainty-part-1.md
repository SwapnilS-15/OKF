---
type: Paper Section
title: "C.2 Calibration and uncertainty (part 1 of 2)"
description: "HELM, C General metrics › C.2 Calibration and uncertainty (part 1 of 2), pp. 131–133."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["C General metrics", "C.2 Calibration and uncertainty"]
pages: [131, 133]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=131"
    title: "Holistic Evaluation of Language Models, pp. 131–133"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# C.2 Calibration and uncertainty (part 1 of 2)

*Holistic Evaluation of Language Models › C General metrics › C.2 Calibration and uncertainty · pp. 131–133*

[p. 131]

We first setup some formal notation, then state the metrics in the population (“infinite data”) setting, and finally give formulas for the metrics that we actually compute on finite data.

**Formal setup.** We measure calibration metrics for classification tasks. Given an input x, let the true label be y ∈ [k] = {1, . . . , k} and the model’s predicted probability be p ∈ [0, 1] where Pj pj = 1. Here, pj denotes the model’s confidence that the true label is j. Let yˆ = arg maxj∈[k] pj be the model’s predicted label, and p = maxj∈[k] pj denote the model’s confidence in its predicted label yˆ (the model’s “top probability”). Note that x, y, p, y, p ˆ are all random variables.

93More information on these and other ranking metrics can be found at [https://ir-measur.es/en/latest/measures.html.](https://ir-measur.es/en/latest/measures.html.)

[p. 132]

**Population metrics.** We first define the metrics in the population setting—intuitively, the population setting corresponds to having infinite data. The expected calibration error (ECE) examines the difference between the model’s top probability p and the probability the model is correct (y = ˆy) given p:

For selective classification, we first need to define two key concepts: coverage and accuracy. Given a threshold t ≥ 0, the coverage c(t) is the fraction of examples for which the model’s predicted confidence is at least t:

The coverage c(t) is non-increasing in t because when t is higher there will be fewer examples where the model is more confident than t.

The selective accuracy a(t) at a threshold t ≥ 0 is the accuracy for all examples where the model’s predicted confidence is at least t:94

otherwise

The selective accuracy a(t) is often increasing in t for most machine learning models, however this need not be the case (Jones et al., 2021).

The selective coverage-accuracy area (SCAA) plots the selective accuracy (on the y-axis) against the coverage (on the x-axis), and calculates the area under the curve. Formally, we have:

The selective-accuracy at 10% (acc@10%) is the selective accuracy at the threshold t′95 where the coverage c(t′) is 10%—this corresponds to the accuracy on the 10% of examples that the model is most confident on (the model is allowed to abstain on all the remaining examples where it is less confident).

acc@10% = a(t′), where c(t′) = 0.1.

**Finite sample metrics.** Suppose we have an evaluation dataset [(p1, y1, yˆ1, p), . . . ,(pn, yn, yˆn, p)], 1 n where each (pi, yi, yˆi, p) is sampled independently from the same distribution as (p, y, y, p ˆ) defined i in the Setup above. Recall that p is the model’s predicted probability vector, y is the true label, yˆ is the model’s predicted label, and p = pyˆ is the model’s probability for its prediction yˆ (the model’s “top probability”). For convenience, suppose that the evaluation dataset is sorted in decreasing order of the model’s top-probability p, that is for all i ≤ j, we have p i ≥ p. j

Following prior work, we evaluate the ECE by binning the model’s predictions into m bins. Note that some form of binning is necessary, otherwise we cannot estimate the conditional expectation E[y = ˆy | p]. We select a set of m intervals (“bins”) I1, . . . Ik that partition [0, 1] (that is, the intervals do not overlap and they cover [0, 1]). We choose uniform-mass bins (Kumar et al., 2019), where an equal number of p values fall into each bin.

Formally, we define the bin-count ni of a bin i as:

94We have a special case in the definition when c(t) = P(p ≥ t) = 0. This is because the definition of the selective accuracy involves a conditional expectation, which would be undefined if the condition never holds. However, this is just for mathematical convenience and the reader should feel free to ignore the edge case for simplicity.

95There can be multiple values t where c(t) = 0, however this will in fact not change the definition because if c(t1) = c(t2) where t1 ≤ t2 then P(t1 ≤ p ≤ t2) = 0, because c(t2) = c(t1) + P(t1 ≤ p ≤ t2) = 0 and all these quantities are non-negative. The reader should feel free to ignore this edge case for simplicity.

[p. 133]

We choose bins such that the ni are equal for every bin. The model’s average top probability pˆi in bin i is the average of its top probabilities pmax that fall in the i-th bin Ii. j

The accuracy aˆi of the model in bin i is the number of examples the model gets correct when its top probability falls in the i-th bin Ii.

Then the estimated ECE (m-bins) is given by:

For the selective classification metrics, let ar denote the accuracy for the r most confident examples (recall that the examples are sorted in decreasing order of pmax) j

The estimated selective-accuracy at C% (acc@C%) is given by the accuracy of the 10% of examples in the evaluation data that the model is most confident on:

acc@C% \ = ⌊nC/100⌋

am for all m. Graphically,

## Links

- Topic: [Calibration](/topics/calibration.md)
- Continues in: [C.2 Calibration and uncertainty (part 2)](/papers/helm/c-2-calibration-and-uncertainty-part-2.md)
- Previous section: [C.1.5 Reasoning](/papers/helm/c-1-5-reasoning.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
