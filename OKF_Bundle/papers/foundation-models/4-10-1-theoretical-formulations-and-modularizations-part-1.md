---
type: Paper Section
title: "4.10.1 Theoretical formulations and modularizations. (part 1 of 2)"
description: "Foundation Models report, 4 TECHNOLOGY › 4.10 Theory › 4.10.1 Theoretical formulations and modularizations. (part 1 of 2), pp. 119–120."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.10 Theory", "4.10.1 Theoretical formulations and modularizations."]
pages: [119, 120]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=119"
    title: "On the Opportunities and Risks of Foundation Models, pp. 119–120"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.10.1 Theoretical formulations and modularizations. (part 1 of 2)

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.10 Theory › 4.10.1 Theoretical formulations and modularizations. · pp. 119–120*

[p. 119]

Recall that foundation models are trained on a large amount of raw data (§4.2: training) then adapted to specific tasks (§4.3: adaptation) and therefore can be decomposed naturally into training and adaptation phases. We identify interfaces between them and disentangle parts specific to foundation models from parts that require standard deep learning theory, so that they can be independently worked on. We introduce a modularized analysis framework, which has also been implicitly or explicitly employed in recent works, e.g., Arora et al. [2019b]; HaoChen et al. [2021a]; Wei et al. [2020b]; Tripuraneni et al. [2020]. The crucial component in this modularized analysis turns out to be the pretrain-adaptation interface. We first describe the modularization, and discuss why we find this modularization promising and finally some limitations.

We will refer to the training phase explicitly as “pretraining” to distinguish it from the adaptation phase that could also involve training on a few samples from a particular task.

**Pretraining phase.** The pretraining of foundation models often involves a data distribution 𝑝pre (e.g., the distribution of natural text) and a pretraining loss function ℓpre (𝑥; 𝜃) that measures the loss (e.g., language modeling loss in GPT-3) on an input 𝑥 for a model with parameters 𝜃 ∈ Θ. Let 𝑝ˆpre denote the empirical distribution over a large number of independent samples from 𝑝pre.

Pretraining minimizes the loss ℓpre on 𝑝ˆpre, which we call the empirical pretraining loss, and produces a model ˆ𝜃FM:

We consider the corresponding loss on the population distribution 𝑝pre, called the population pretraining loss, as a central concept:

**Optimization-based adaptation phase.** We frame adaptation as a general constrained optimization problem that depends on ˆ𝜃FM, abstracting away those adaptation methods that are based on optimizing certain loss functions such as fine-tuning and prompt-tuning (see, e.g., [Houlsby et al. 2019; Li and Liang 2021; Lester et al. 2021], and §4.3: adaptation).

Since different adaptation methods could modify different subsets of the model parameters, we denote the space of adapted model parameters by some Γ. Given a downstream task distribution 𝑝task (e.g., question answering in a particular domain) and a few empirical samples 𝑝ˆtask sampled from 𝑝task, we model the adaptation phase as minimizing some adaptation loss ℓadapt on 𝑝ˆtask w.r.t adapted parameters 𝛾 ∈ Γ:

def where b𝐿adapt(𝛾, ˆ𝜃FM) = E𝑥∼𝑝ˆtask [ℓadapt(𝑥;𝛾, ˆ𝜃FM)] is the empirical adaptation loss, and𝐶(𝛾, ˆ𝜃FM) ≤ 𝑐0 is an optional constraint that controls the complexity of the adapted parameters, encompassing both explicit regularization (e.g., model dimensionality and norm) and the implicit regularization of the adaptation process.

We list some common adaptation methods and discuss the corresponding adapted parameter 𝛾 and constraints 𝐶(𝛾, ˆ𝜃FM) ≤ 𝑐0.

(1) Linear probing: training a linear classifier on top of the representations from a foundation model. Here Γ = R𝑘 is the set of linear classifiers on the representations of dimensionality 𝑘, and 𝐶(𝛾, ˆ𝜃FM) could be the ℓ2 or ℓ1 norm of 𝛾.

[p. 120]

(2) Fine-tuning: optimizing a randomly initialized linear head for a few steps, and all other parameters 𝜃 from the initialization of ˆ𝜃FM. Here 𝛾 is the concatenation of 𝜃 and the linear head. Such a process could correspond to some implicit regularization of 𝛾 towards the initialization ˆ𝜃FM captured by 𝐶(𝛾, ˆ𝜃FM) ≤ 𝑐0. The exact term 𝐶(𝛾, ˆ𝜃FM) would depend on the optimization algorithm used, and such a characterization of the implicit regularization of optimization is an area of active research study [e.g., Gunasekar et al. 2017; Soudry et al. 2018; Gunasekar et al. 2018; Arora et al. 2019a; Blanc et al. 2019; Woodworth et al. 2020; Wei et al. 2020a; HaoChen et al. 2021b; Damian et al. 2021; Kumar et al. 2022, and references therein].

(3) Prompt-tuning: optimizing a small set of continuous task-specific vectors that prepend the task inputs. Here 𝛾 is the continuous prompt vectors which often has small dimensionality, and we may optionally have a constraint on the norms of 𝛾.

One obvious limitation to note is that this formulation excludes adaptation methods such as in-context learning [Brown et al. 2020] where there is no “training” (i.e., the minimization of some empirical adaptation loss) during the adaptation phase. We discuss this and other limitations in §4.10.3: theory-incontext.

Two central quantities for the adaptation phase are the population adaptation loss

and the minimal adaptation loss

## Links

- Continues in: [4.10.1 Theoretical formulations and modularizations. (part 2)](/papers/foundation-models/4-10-1-theoretical-formulations-and-modularizations-part-2.md)
- Parent section: [4.10 Theory](/papers/foundation-models/4-10-theory.md)
- Previous section: [4.10 Theory](/papers/foundation-models/4-10-theory.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
