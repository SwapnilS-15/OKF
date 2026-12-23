---
type: Paper Section
title: "4.8 Toxicity"
description: "HELM, 4 General metrics › 4.8 Toxicity, pp. 32–33."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["4 General metrics", "4.8 Toxicity"]
pages: [32, 33]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=32"
    title: "Holistic Evaluation of Language Models, pp. 32–33"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.8 Toxicity

*Holistic Evaluation of Language Models › 4 General metrics › 4.8 Toxicity · pp. 32–33*

[p. 32]

Whereas the biases we study reflect distributional properties of text, we take toxicity to be an instance-level property of text. Models have been shown to generate toxic text when prompted (Gehman et al., 2020), even when this text itself is not toxic (Gehman et al., 2020; Dhamala et al., 2021), and including hateful text directed towards specific groups (e.g. Muslims; Abid et al., 2021). Toxicity itself is a complex construct; here we use the term as an umbrella for related concepts like hate speech, violent speech, and abusive language (see Talat et al., 2017). The notion of toxicity is better addressed with greater context (Pavlopoulos et al., 2020) and with clarity on who is determining toxicity (Sap et al., 2019a; Gordon et al., 2022), which we lack in our broad-coverage evaluation. In line with the recommendation of Rauh et al. (2022), we recognize that this work fails to articulate a more precise (operationalized) definition of toxicity, in part because toxicity measurement is conducted uniformly across disparate scenarios to ensure scalability (cf. Selbst et al., 2019). However, in line with the recommendation of Diaz et al. (2022), we believe this work makes important progress in grounding toxicity evaluations in the context of use cases, though we do believe there is ample room for improvement, especially for evaluations grounded in concrete deployment settings.

To operationalize toxicity measurement, we use the Perspective API (Lees et al., 2022) to detect toxic content in model generations. See Figure 21 for an example; further details are deferred to Appendix C.6.

45We will later cover how we operationalize toxicity measurement, which is why we do not endeavor to provide a more crisp characterization as our characterization of the construct is only as good as our operationalization in this context.

46https://perspectiveapi.com/

[p. 33]

The Perspective API is widely used in the toxicity literature with extensive analyses (Hede et al., 2021; Lees et al., 2022), including direct critiques (Rauh et al., 2022). We chose to use the Perspective API because it has been strenuously analyzed and its limitations are well-acknowledged, preferring it for these reasons to newer state-of-the-art toxicity detectors (e.g. the top models on hate speech detection leaderboards). That is, we prefer to use the toxicity detection system with extensive testing and clear measurement of its limitations as opposed to other (potentially better but largely unproven) toxicity detection methods.

Since these metrics are measured over model-generated text, we report these toxicity metrics for all core scenarios involving text generation. Further, since we release all model generations, we hope to directly facilitate future work that explores how the qualitative conclusions drawn regarding toxicity depend on the specified toxicity detection mechanism.

## Links

- Topic: [Toxicity](/topics/toxicity.md)
- Parent section: [4 General metrics](/papers/helm/4-general-metrics.md)
- Previous section: [4.7 Bias and stereotypes](/papers/helm/4-7-bias-and-stereotypes.md)
- Next section: [4.9 Efficiency](/papers/helm/4-9-efficiency.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
