---
type: Paper Section
title: "6 Models (part 3 of 3)"
description: "HELM, 6 Models (part 3 of 3), p. 45."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["6 Models"]
pages: [45, 45]
part: [3, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=45"
    title: "Holistic Evaluation of Language Models, p. 45"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 6 Models (part 3 of 3)

*Holistic Evaluation of Language Models › 6 Models · p. 45*

[p. 45]

First, for scenarios which require probabilities and not just completions (e.g. **HellaSwag**, **MS MARCO (regular)**, **The Pile**), we currently are not able to evaluate (possibly because the model itself fundamentally does not yield such probabilities) for T0++ (11B), T5 (11B), UL2 (20B), GLM (130B), and YaLM (100B). Second, for two models (J1-Jumbo v1 (178B), J1-Grande v1 (17B)), the API yields a tokenization error which currently prevents us from reporting results for **NaturalQuestions** (closed-book), though we expect this to be resolved shortly based on correspondence with the model providers. Third, the model probabilities for completions sampled with temperature zero are incorrect for models from AI21 Labs: for this reason, we do not report results for calibration, **MS MARCO (regular)**, and **MS MARCO (TREC)**. We explicitly acknowledge this in Figure 4, which fully explains why we evaluate 96% of the (model, scenario) pairs instead of 100%.

**Model contamination.** While we provide some information on the models we evaluate in Table 5, with further details in Appendix I, we emphasize that we have uneven and usually limited information on the training procedure for these models (see Liang et al., 2022). Consequently, we generally lack a precise characterization of, and access to, the training data for these models with notable exceptions including the ROOTS corpus for BLOOM (176B) as well as the Pile corpus along with further training details for GPT-J (6B) and GPT-NeoX (20B) (see Biderman et al., 2022). Without such access and/or disclosure of contamination by model providers, we cannot verify whether the model was trained on the data we evaluate it on. This concern is heightened given we evaluate in a few-shot manner (as we discuss in §7: prompting), so the model being trained on data drawn from this evaluation distribution, even beyond the exact evaluation instances, could compromise the legitimacy/purity of such few-shot evaluation. For this reason, we flag known instances of model contamination (i.e. where the model creators have disclosed possible contamination for a given scenario) when we report results, and compile this known evidence in Appendix G, though overall it is still largely limited. We encourage more proactive documentation/disclosure of model contamination, as well as the use of canaries or other methods for minimizing contamination, for future work on language model development to maintain the health of the evaluation ecosystem.

**Fairness of evaluation.** We prioritize standardization: models are evaluated on the same scenarios, for the same metrics, and with the same prompts for 5-shot prompting. However, the models themselves can require vastly different resources to produce, which are only partially accounted for by our measurements of efficiency as one class of costs. In this sense alone, the evaluation can be seen as unfair (cf. Linzen, 2020; Bommasani et al., 2021, §4.4). Even beyond this, particular models may be better suited for specific scenarios, metrics, prompts, and broader adaptation methods. As an example, we evaluate T0++ (11B) in a 5-shot fashion, whereas the model was designed for 0-shot prompting, and T5 (11B) similarly was neither designed for in-context learning nor to follow instructions in prompts. As one concrete recommendation as the language modeling space matures, we recommend model developers explicitly declare how their models should be evaluated and what the scope is of their generality/when models should be preferred. We believe this disclosure will help to strike a productive balance between the general-purpose possibilities for language models in the abstract and what is concretely sensible for a given model.

## Links

- Topic: [Data contamination](/topics/data-contamination.md)
- Previous part: [6 Models (part 2)](/papers/helm/6-models-part-2.md)
- Next section: [7 Adaptation via prompting](/papers/helm/7-adaptation-via-prompting-part-1.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
