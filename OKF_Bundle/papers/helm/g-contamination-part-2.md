---
type: Paper Section
title: "G Contamination (part 2 of 2)"
description: "HELM, G Contamination (part 2 of 2), p. 156."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["G Contamination"]
pages: [156, 156]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=156"
    title: "Holistic Evaluation of Language Models, p. 156"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# G Contamination (part 2 of 2)

*Holistic Evaluation of Language Models › G Contamination · p. 156*

[p. 156]

In light of this, we attempt to document known evidence of contamination when possible (see Table 13). In particular, beyond models being exposed to the specific evaluation instances, we also consider models contaminated for our purposes if they are exposed to the evaluation distribution, because this compromises the legitimacy of claims about the few-shot capabilities of models, even though this training may be very intentional. Given the evidence we observed, we differentiate **strong** contamination, where the model is extensively exposed to model from the evaluation distribution, from **weak** contamination, where the model only sees a marginal fraction of data from the evaluation distribution. We also note that the strength of this evidence can differ: for example, some of the existing evidence is obtained through heuristic n-gram overlap whereas other is known from different knowledge regarding how the training data was constructed. We encourage model providers of both existing and future models to provide more information on train-test contamination to allow the community to be informed about the validity and legitimacy of specific evaluation results, both for HELM and for other evaluations. For HELM, the evidence of contamination will be tracked on Github.

## Links

- Previous part: [G Contamination (part 1)](/papers/helm/g-contamination-part-1.md)
- Next section: [H Priority system](/papers/helm/h-priority-system-part-1.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
