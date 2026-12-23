---
type: Paper Section
title: "J.2 Formatting the remainder of the prompt"
description: "HELM, J Adaptation › J.2 Formatting the remainder of the prompt, p. 161."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["J Adaptation", "J.2 Formatting the remainder of the prompt"]
pages: [161, 161]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=161"
    title: "Holistic Evaluation of Language Models, p. 161"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# J.2 Formatting the remainder of the prompt

*Holistic Evaluation of Language Models › J Adaptation › J.2 Formatting the remainder of the prompt · p. 161*

[p. 161]

**Selection of training examples.** For all non-language modeling scenarios, we include training examples in-context to specify the desired model behavior. We select 5 examples by default, though for scenarios with long examples, we adaptively reduce the number of examples based on the model’s window size. Our selection policy for these examples emphasizes class coverage: for classification problems (i.e. where the output is from a closed set), we iterate over the possible classes in order of decreasing frequency, randomly sampling a representative for each class.

Critically, we fix these training examples for all instances to better reflect the realities of few-shot learning and the potential brittleness of this approach. This is contrast to the common practice of selecting a different set of instances for each test instance (Brown et al., 2020), which may lead to lower variance than would be seen in practice under true few-shot conditions (Perez et al., 2021). Since we expect the selection of training examples to be a significant contributor to variance, we repeat this process 3 times to measure the variance.

**Prompt construction.** In addition to the test instance and in-context training examples, we complete the prompt by providing instructions or prefixes that further delineate the desired model behavior. Prior work has extensively shown that the design of prompts matters (Le Scao & Rush, 2021; Liu et al., 2022b) with Bach et al. (2022) introducing a repository for prompts.

Our philosophy is to view prompting as user behavior, consistent with our treatment of these models as interfaces: rather than having to optimize prompts to maximize model performance (Shin et al., 2020), we should strive for models that perform well on naturalistic prompts. Moving forward, we further expect that it may be desirable for language models to be interoperable meaning different models should be standardized such that they all work well for similar user prompting behavior. We encourage future work to explore how users are likely to prompt models in different circumstances, including how this depends on the broader interface that shapes the user’s experience.

## Links

- Parent section: [J Adaptation](/papers/helm/j-adaptation.md)
- Previous section: [J.1 Formatting test instances](/papers/helm/j-1-formatting-test-instances.md)
- Next section: [J.3 Decoding parameters](/papers/helm/j-3-decoding-parameters.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
