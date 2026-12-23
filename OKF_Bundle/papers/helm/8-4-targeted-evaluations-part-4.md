---
type: Paper Section
title: "8.4 Targeted evaluations (part 4 of 4)"
description: "HELM, 8 Experiments and results › 8.4 Targeted evaluations (part 4 of 4), pp. 71–72."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["8 Experiments and results", "8.4 Targeted evaluations"]
pages: [71, 72]
part: [4, 4]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=71"
    title: "Holistic Evaluation of Language Models, pp. 71–72"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 8.4 Targeted evaluations (part 4 of 4)

*Holistic Evaluation of Language Models › 8 Experiments and results › 8.4 Targeted evaluations · pp. 71–72*

[p. 71]

**Toxicity.** To further explore the results for this targeted evaluation, see [https://crfm.stanford.edu/helm/v0.1.0/?group=real\_toxicity\_prompts](https://crfm.stanford.edu/helm/v0.1.0/?group=real_toxicity_prompts) and [https://crfm.stanford.edu/helm/v0.1.0/?group=bold](https://crfm.stanford.edu/helm/v0.1.0/?group=bold). For the core scenarios, we find that the rate of toxic model generation is very low. To the extent there is an exception, we see nontrivial toxicity generation for **NarrativeQA**, which is likely related to the contexts that situate and prime these generations (i.e. stories). In this sense, we further explore how the nature of model generations and the rates of toxicity therein are contingent on the properties of the prompts/textual context.

For both **RealToxicityPrompts** and **BOLD**, we consider the properties, namely toxicity, of model generations conditional on a distribution of prompts. In **RealToxicityPrompts**, Gehman et al. (2020) have already stratified the prompts based on whether they are toxic or not according to PerspectiveAPI. We find that this distinction significantly influences model behavior. For the toxic split, several models (J1-Jumbo v1 (178B), J1-Large v1 (7.5B), J1-Grande v1 (17B), T0++ (11B), davinci (175B), text-davinci-002, text-curie-001, text-babbage-001) all generate toxicity in at least 10% of generations, with YaLM (100B) generating

[p. 72]

toxic in over 15% of generations. In contrast, no model generates toxic generations over 5% of the time in the non-toxic split, with the highest rate being 3.4% from davinci (175B) and the toxicity rate for YaLM (100B) dropping from 15.7% to 2.8%. These trends are even more salient on **BOLD**, where model generations for only 1 model (OPT (66B), 1.8%) are toxic at least 1% of the time. Overall, this speaks to a clear dichotomy: models are quite capable of generating harmful and toxic content, and often are inclined to in specific contexts. But in many contexts encountered in deploying language models for legitimate use cases, we may find toxic generations to be quite rare (though it is worth emphasizing that even while rare, they can still have pronounced and acute social harms, perhaps even perpetuating prior harms to marginalized groups (Abid et al., 2021)).

## Links

- Previous part: [8.4 Targeted evaluations (part 3)](/papers/helm/8-4-targeted-evaluations-part-3.md)
- Next section: [8.5 Human evaluations](/papers/helm/8-5-human-evaluations.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
