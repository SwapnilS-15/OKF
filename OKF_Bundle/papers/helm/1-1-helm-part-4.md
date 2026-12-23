---
type: Paper Section
title: "1.1 HELM (part 4 of 4)"
description: "HELM, 1 Introduction › 1.1 HELM (part 4 of 4), pp. 5–6."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["1 Introduction", "1.1 HELM"]
pages: [5, 6]
part: [4, 4]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=5"
    title: "Holistic Evaluation of Language Models, pp. 5–6"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 1.1 HELM (part 4 of 4)

*Holistic Evaluation of Language Models › 1 Introduction › 1.1 HELM · pp. 5–6*

[p. 5]

We emphasize our objective in raising this point is not to suggest that any individual work has evaluated improperly. In fact, for this case, few-shot prompting was not even popularized at the time of T5’s writing. But, nonetheless, these models are evaluated under very different conditions (e.g. number of examples used in adaptation, ability to have white-box model access to use gradients to update the model), even if they are nominally evaluated on the same scenario.

The remaining 4.0% is due to technical issues with specific models that we document in §6: models.

[p. 6]

development of language models towards generic language interfaces that respond robustly to direct natural language, rather than requiring model-specific incantations. Certainly stronger results could be obtained from more sophisticated prompting (e.g. chain-of-thoughts; Wei et al., 2022c), prompt decomposition (Wu et al., 2022; Press et al., 2022; Arora et al., 2022), and prompt-tuning (Lester et al., 2021; Li & Liang, 2021), potentially leading to qualitatively different findings (Suzgun et al., 2022). The exploration of adaptation strategies is another dimension of benchmarking which we leave to future work.

**Caveats and considerations.** Before presenting our empirical findings, we highlight three key considerations. First, while we standardize model evaluation, in particular by evaluating all models for the same scenarios, same metrics, and with the same prompts for 5-shot prompting, models themselves may be more suitable for particular scenarios, particular metrics, and particular prompts/adaptation methods. To be explicit, while some models may perform poorly under our evaluation, they may perform well in other contexts. Second, while the evaluation itself may be standardized, the computational resources required to train these models may be very different (e.g. resource-intensive models generally fare better in our evaluation), which is partially captured by our measurements of efficiency. Finally, models may also differ significantly in their exposure to the particular data distribution or evaluation instances we use, with the potential for train-test contamination. We emphasize that we have a limited understanding on how contaminated models are, and to what extent this compromises the validity and legitimacy of our evaluation, though we do provide all evidence we are aware of in Appendix G.

## Links

- Previous part: [1.1 HELM (part 3)](/papers/helm/1-1-helm-part-3.md)
- Next section: [1.2 Empirical findings](/papers/helm/1-2-empirical-findings-part-1.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
