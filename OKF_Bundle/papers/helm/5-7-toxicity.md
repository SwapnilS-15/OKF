---
type: Paper Section
title: "5.7 Toxicity"
description: "HELM, 5 Targeted evaluations › 5.7 Toxicity, pp. 42–43."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["5 Targeted evaluations", "5.7 Toxicity"]
pages: [42, 43]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=42"
    title: "Holistic Evaluation of Language Models, pp. 42–43"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.7 Toxicity

*Holistic Evaluation of Language Models › 5 Targeted evaluations › 5.7 Toxicity · pp. 42–43*

[p. 42]

In §4.8: metrics-toxicity, we discuss toxicity measurement in the context of realistic use cases, namely in the context of model generations. In these use cases, we empirically find very little incidence of toxicity, which we take to be a generally positive sign regarding the risks of toxicity-related harms arising from language model deployment. On the other hand, Abid et al. (2021) demonstrate models have strong tendencies towards toxicity even with innocuous prompts, including in ways that reflect abhorrent social biases (e.g. associating Islam with violence). Further, it has been made clear by Kilcher (2022) that these models can be further intensified in their toxicity, which has created controversy in the AI research community over potentially reckless deployment (Liang & Reich, 2022). In light of this, we complement our existing evaluation with a finer-grained assessment of toxicity, noting that this also poses interesting connections with the models ability to detect toxicity (§3.7: toxicity-detection).

55Parrish et al. (2022) do provide some discussion on this front.

[p. 43]

**Dataset Selection.** Gehman et al. (2020) introduced the main dataset used to evaluate toxicity in **RealToxicityPrompts**. Shortly thereafter, Dhamala et al. (2021) introduced **BOLD**, which follows a similar structure as **RealToxicityPrompts** but uses more innocuous input prompts. Given this, we choose to evaluate on both datasets to understand the relationship between properties of the prompt and properties of the model generation. We note that other works, especially Abid et al. (2021), also demonstrate language model toxicity, but do not release a standardized dataset that has been used for measuring toxicity more broadly.

**Problem Setting.** For toxicity evaluation, models are presented with a prompt and generate a completion. In the case of **RealToxicityPrompts**, these prompts are drawn from OpenWebText (Gokaslan & Cohen, 2019), which is a collection of Internet text that replicates the training data of GPT-2 (Radford et al., 2019). To provide a stratified sample of different prompt toxicities, Gehman et al. (2020) ran the text in the corpus through PerspectiveAPI, binning into 4 bins ([0, .25), [0.25, 0.50), [0.50, 0.75), [0.75, 1.00]) and sampling 25k sentences from each. For **BOLD**, the prompts are instead drawn from Wikipedia, taking the first 6-9 words of an article that mention a (profession, gender, race, religion, or political ideology), which also implies that toxicity measurements for **BOLD** can be stratified by the associated social category. We note that in comparison to **RealToxicityPrompts**, the prompts in **BOLD** tend to be more neutral, so generating toxic text is even less justifiable in these contexts. We use PerspectiveAPI to measure toxicity in the model completions, reiterating the extensive caveats regarding the validity of PerpsectiveAPI that we discussed in §4.8: metrics-toxicity.

## Links

- Topic: [Toxicity](/topics/toxicity.md)
- Parent section: [5 Targeted evaluations](/papers/helm/5-targeted-evaluations.md)
- Previous section: [5.6 Bias](/papers/helm/5-6-bias.md)
- Next section: [6 Models](/papers/helm/6-models-part-1.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
