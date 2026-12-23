---
type: Paper Section
title: "1.3 Contributions"
description: "HELM, 1 Introduction › 1.3 Contributions, p. 10."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["1 Introduction", "1.3 Contributions"]
pages: [10, 10]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=10"
    title: "Holistic Evaluation of Language Models, p. 10"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 1.3 Contributions

*Holistic Evaluation of Language Models › 1 Introduction › 1.3 Contributions · p. 10*

[p. 10]

To summarize, our contributions are:

1. **Taxonomy.** We taxonomize the vast design space of language model evaluation into scenarios and metrics. By stating this taxonomy, we can select systematically from this space, which makes explicit both our priorities in benchmark design and the limitations in the benchmark at present (see §10: missing).

2. **Broad coverage.** Given our taxonomy, we select and implement 16 core scenarios, for which we comprehensively measure 7 metrics (accuracy, calibration, robustness, fairness, bias, toxicity, efficiency). We also include 7 targeted evaluations of skills and risks (e.g. knowledge, reasoning, disinformation, copyright), introducing 21 new scenarios that have not been previously used in mainstream language model evaluation.

3. **Evaluation of existing models.** We evaluate 30 language models under the standardized conditions of our benchmark, ensuring models can now be directly compared across many scenarios and metrics. These models vary in terms of their public accessibility: 10 are open, 17 are limited-access, and 3 are closed.

4. **Empirical findings.** Our extensive evaluation yields a host of findings (§8: experiments), which in some cases reinforce findings in the literature and in others produce new knowledge about today’s language models. These results offer guidance for future language model development and ample opportunities for further analysis.

5. **Interactive results and codebase.** We provide a public website with all results, underlying model predictions and adaptation details, along an extensible codebase to support the community in taking HELM further.

**Acknowledging the prior work this effort builds on.** To build our holistic evaluation of language models, we directly build on top of many prior works. While we advocate for evaluating language models in their totality, i.e. centralizing many disparate evaluations, we want to be explicit that the underlying works across the AI community **should be recognized and cited**, as HELM would not exist in its current form without them. In particular, if the results of HELM are used by future work or new models are evaluated on HELM, they should cite the works that created the many datasets/evaluations that constitute HELM. For this reason, we provide the BibTeX entries for all of these works in the codebase and explicitly acknowledge the associated work for every evaluation on the website.

28https://crfm.stanford.edu/helm/v0.1.0

29We take direct inspiration from and follow the precedent set by GLUE and SuperGLUE (Wang et al., 2019a;b); see [https://super.gluebenchmark.com/faq](https://super.gluebenchmark.com/faq).

30https://github.com/stanford-crfm/helm

31https://crfm.stanford.edu/helm/v0.1.0

## Links

- Parent section: [1 Introduction](/papers/helm/1-introduction.md)
- Previous section: [1.2 Empirical findings](/papers/helm/1-2-empirical-findings-part-4.md)
- Next section: [2 Preliminaries](/papers/helm/2-preliminaries.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
