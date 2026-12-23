---
type: Paper Section
title: "10.2 Missing metrics"
description: "HELM, 10 What is missing › 10.2 Missing metrics, p. 79."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["10 What is missing", "10.2 Missing metrics"]
pages: [79, 79]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=79"
    title: "Holistic Evaluation of Language Models, p. 79"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 10.2 Missing metrics

*Holistic Evaluation of Language Models › 10 What is missing › 10.2 Missing metrics · p. 79*

[p. 79]

As we enumerate in Table 3, there are numerous desiderata that we could have for AI systems and language technologies that we do not currently evaluate. In large part, what we currently measure in HELM reflects what is feasible given the the information and access we have to language models. Further, given language models may be integrated in broader systems, we do not currently taxonomize nor evaluate desiderata (e.g. physical safety when language models serve as interfaces for robotic control and manipulation) of these broader systems. For the desiderata we do taxonomize, beyond having to improve model access to adequately measure them, we specifically highlight (i) user experience, given models increasingly function as user interfaces (see Lee et al., Forthcoming), (ii) linguistic plausibility, given models show language capabilities that invite comparison with humans (see Linzen, 2020), and (iii) provenance/credibility, given current modeling approaches often forsake provenance in favor of other desiderata (see Metzler et al., 2021; Khattab et al., 2021).

For the metrics we do measure, we highlight the following specific axes for improvement. For both robustness and fairness when using perturbations, appropriate estimation of when perturbations should be introduced (see Dhole et al., 2021; Ziems et al., 2022) remains a challenge for constructing synthetic data that is realistic. Further, when using contrast sets to measure robustness equivariance and demographic metadata to measure performance disparities, availability of these resources is the key challenge, especially for more generative scenarios. For social bias, the validity of our measures has largely not been verified, and the broader study of biases in model generations when situated in realistic contexts (i.e. without assuming access to specific metadata) remains quite open. Similarly for toxicity, we resort to using the PerspectiveAPI in spite of its established flaws, and broader protocols that would enable toxicity measurement that reflects the perspectives of different social groups and individuals would be desirable (Gordon et al., 2022). Finally, for measurement of training and inference efficiency, improving the reliable disclosure of necessary information would help ensure the accurate measurement of computational costs, environmental emissions, and various runtimes.

## Links

- Parent section: [10 What is missing](/papers/helm/10-what-is-missing.md)
- Previous section: [10.1 Missing scenarios](/papers/helm/10-1-missing-scenarios-part-2.md)
- Next section: [10.3 Missing targeted evaluations](/papers/helm/10-3-missing-targeted-evaluations.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
