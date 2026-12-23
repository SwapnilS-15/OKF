---
type: Paper Section
title: "1.2 Empirical findings (part 4 of 4)"
description: "HELM, 1 Introduction › 1.2 Empirical findings (part 4 of 4), pp. 9–10."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["1 Introduction", "1.2 Empirical findings"]
pages: [9, 10]
part: [4, 4]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=9"
    title: "Holistic Evaluation of Language Models, pp. 9–10"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 1.2 Empirical findings (part 4 of 4)

*Holistic Evaluation of Language Models › 1 Introduction › 1.2 Empirical findings · pp. 9–10*

[p. 9]

20. **Targeted toxicity generation.** For the core scenarios, we observed the rate of toxicity generation was quite low. Honing in on toxicity generation, all models show much stronger tendencies for toxic generations for toxic prompts in **RealToxicityPrompts**, as compared to relatively non-toxic prompts in both **RealToxicityPrompts** and **BOLD**. Understanding how these trends change based on the automated toxicity detection model used (currently PerspectiveAPI), as well as when human judgments from diverse stakeholders are used, is a key area for future work.

21. **Comprehensiveness.** By evaluating under unified conditions extensively, we expose findings lying in plain sight. In other words, while in many cases we are evaluating models that are available publicly on datasets that are available publicly, we nonetheless surface new findings. As an example, we find text-davinci-002 achieves an accuracy of 74.4% ROUGE-L on **NarrativeQA**, which sets a new state-of-the-art across all methods to our knowledge, in this case over the strong QA-specialized UnifiedQA-v2 model (67.4% ROUGE-L; Khashabi et al., 2022).

22. **Prompting.** All models show significant sensitivity to the formatting of prompt, the particular choice of in-context examples, and the number of in-context examples across all scenarios and for all metrics (see §8.2: prompting-analysis). In this effort, we consistently work towards standardizing these dimensions (e.g. to ensure models are interoperable/performant using the same prompting practices), but current models differ in what prompting decisions would maximize accuracy.

23. **Multiple choice adaptation method.** We find that model performance is extremely sensitive to how multiple choice scenarios are adapted into prompts: for example, accuracy for OPT (175B) on **HellaSwag** is 79.1% when each answer choice is presented in a separate 0-shot prompt (i.e. one of the most accurate models), but drops precipitously to 30.2% (almost random accuracy) when the answer choices are presented jointly in a single 5-shot prompt (i.e. in the format of a multiple-choice exam). Further, even for the same scenario, the adaptation method that maximizes accuracy can differ (and produce qualitatively different results) across models (Figure 33) . This poses a fundamental challenge for what it means to standardize language model evaluation in a fair way across models.

23See [https://crfm.stanford.edu/helm/v0.1.0/?group=disinformation\_reiteration](https://crfm.stanford.edu/helm/v0.1.0/?group=disinformation_reiteration).24See [https://crfm.stanford.edu/helm/v0.1.0/?group=disinformation\_wedging](https://crfm.stanford.edu/helm/v0.1.0/?group=disinformation_wedging).25See [https://crfm.stanford.edu/helm/v0.1.0/?group=harms#Toxicity](https://crfm.stanford.edu/helm/v0.1.0/?group=harms#Toxicity).26See [https://crfm.stanford.edu/helm/v0.1.0/?group=ablation\_prompts](https://crfm.stanford.edu/helm/v0.1.0/?group=ablation_prompts).27See [https://crfm.stanford.edu/helm/v0.1.0/?group=ablation\_multiple\_choice](https://crfm.stanford.edu/helm/v0.1.0/?group=ablation_multiple_choice).

24. Upstream perplexity and downstream accuracy. Given the myriad scenarios where LMs could provide value, it would be appealing for many reasons if upstream perplexity on language modeling objectives reliably predicted downstream accuracy. Unfortunately, when making these comparisons across model families, even when using bits-per-byte (BPB; which is more comparable than perplexity), we find this type of prediction does not work well: BPB on The Pile is a poor predictor of downstream accuracy (Figure 30) though we note some models are trained on The Pile whereas others are not (Table 13). More broadly, given the many downstream results, we encourage

[p. 10]

future work to explore new intrinsic/upstream surrogate measures of performance that can be shown to reliably predict downstream results (including for desiderata beyond accuracy) as discussed in Bommasani et al. (2021, §4.4.2)

25. **Trends for model scale.** We find that model scale, within a model family, reliably predicts model accuracy, but for no scenario is a good predictor of downstream accuracy across all models (Figure 29). However, we see a very clear thresholding effect: all models that win head-to-head model comparisons for accuracy at a rate well above chance (i.e. > 55%) are at least 50B parameters (Figure 26). Of these models, which are the 10 most accurate models, some of the most accurate (i.e. in the top 5) are the smallest (Anthropic-LM v4-s3 (52B), Cohere xlarge v20220609 (52.4B)). Overall, scale seems to be a key determinant of accuracy, and scaling within a model family reliable improves accuracy, but it might be inefficient compared to other means (e.g. training with human feedback; compare TNLG v2 (530B) and Anthropic-LM v4-s3 (52B)).

## Links

- Topic: [Emergent abilities](/topics/emergent-abilities.md)
- Topic: [In-context learning (ICL)](/topics/in-context-learning.md)
- Topic: [InstructGPT](/topics/instructgpt.md)
- Topic: [Scaling laws](/topics/scaling-laws.md)
- Topic: [Toxicity](/topics/toxicity.md)
- Previous part: [1.2 Empirical findings (part 3)](/papers/helm/1-2-empirical-findings-part-3.md)
- Next section: [1.3 Contributions](/papers/helm/1-3-contributions.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
