---
type: Paper Section
title: "4.10.1 Theoretical formulations and modularizations. (part 2 of 2)"
description: "Foundation Models report, 4 TECHNOLOGY › 4.10 Theory › 4.10.1 Theoretical formulations and modularizations. (part 2 of 2), pp. 120–121."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.10 Theory", "4.10.1 Theoretical formulations and modularizations."]
pages: [120, 121]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=120"
    title: "On the Opportunities and Risks of Foundation Models, pp. 120–121"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.10.1 Theoretical formulations and modularizations. (part 2 of 2)

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.10 Theory › 4.10.1 Theoretical formulations and modularizations. · pp. 120–121*

[p. 120]

**Separate analysis for modularized phases.** Existing generalization theory for standard supervised learning aims to show that b𝐿pre ≈ 𝐿pre and b𝐿adapt ≈ 𝐿adapt. Addressing these questions specifically for deep nets is an active research area. We can also leverage the standard learning theory decomposition to bound the final downstream task loss by the excess generalization error and the minimal adaptation loss as follows.

where the generalization error captures the closeness between 𝐿adapt andb𝐿adapt.89 The decomposition and relationship between these key quantities are shown in Figure 22. The generalization and optimization arrows, as argued above, largely reduce to deep learning theory in the supervised setting. What we are left with is the main challenge with foundation models, which is to understand why the minimal adaptation loss 𝐿adapt( ˆ𝜃FM) can be small as a result of a small pretraining population∗ loss, which study in §4.10.2: theory-interface.

The work of Arora et al. [2019b] pioneered the pursuit of this question by bounding from above 𝐿★ adapt(ˆ𝜃FM) by 𝐿pre (ˆ𝜃FM) in the context of contrastive learning, and HaoChen et al. [2021a]; Tosh et al. [2020, 2021] relax the data assumptions. Other pretraining methods successfully analyzed

𝐿adapt(𝛾★, ˆ𝜃FM) = 𝐿badapt(𝛾★

task, ˆ𝜃FM) − 𝐿★

task is the minimizer of (5). (6) follows easily be using

𝐿badapt(𝛾task, ˆ𝜃FM) ≤ 𝐿badapt(𝛾★ task, ˆ𝜃FM).

adapt( ˆ𝜃FM), where 𝛾★

88It may not always be feasible to characterize the inductive bias of adaptation via an explicit constraint 𝐶(𝛾, ˆ𝜃FM) ≤ 𝑐0. The modularization we propose is also applicable in these cases, but for notational simplicity, we focus on the case where implicit regularization can be approximated via an explicit constraint.

89More precisely, the generalization error term is the sum of 𝐿adapt(𝛾task, ˆ𝜃FM) −𝐿badapt(𝛾task, ˆ𝜃FM) and 𝐿badapt(𝛾★

[p. 121]

under this framework (implicitly or explicitly) include pretraining with language models [Wei et al. 2021] or self-supervision [Lee et al. 2020a], with self-training algorithms [Wei et al. 2020b; Cai et al. 2021], and with multiple supervised tasks [Tripuraneni et al. 2020; Du et al. 2020].

## Links

- Previous part: [4.10.1 Theoretical formulations and modularizations. (part 1)](/papers/foundation-models/4-10-1-theoretical-formulations-and-modularizations-part-1.md)
- Next section: [4.10.2 Why is the pretraining-adaptation interface interesting?.](/papers/foundation-models/4-10-2-why-is-the-pretraining-adaptation-interface-inte-part-1.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
