---
type: Paper Section
title: "4.1 Taxonomy (part 1 of 2)"
description: "HELM, 4 General metrics › 4.1 Taxonomy (part 1 of 2), pp. 25–26."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["4 General metrics", "4.1 Taxonomy"]
pages: [25, 26]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=25"
    title: "Holistic Evaluation of Language Models, pp. 25–26"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.1 Taxonomy (part 1 of 2)

*Holistic Evaluation of Language Models › 4 General metrics › 4.1 Taxonomy · pp. 25–26*

[p. 25]

What does it mean for a system to be useful? Too often in AI, this has come to mean the system should be accurate in an average sense. While (average) accuracy is an important, and often necessary, property for a system (Raji et al., 2022), accuracy is often not sufficient for a system to be useful/desirable. As a community grounded in a plurality of values, we should determine system performance by considering how systems profile along these many axes.

To enumerate a set of desiderata, akin to our set for tasks, we began by considering desiderata studied in the NLP community. Unfortunately, while many of the desiderata we independently came up with are

[p. 26]

well-studied by the NLP community, some are not codified in specific tracks/areas (e.g. uncertainty and calibration). Therefore, we expanded our scope to all AI conferences, drawing from a list of AI conference deadlines. For brevity, we chose to exclude venues associated with other modalities beyond language (namely computer vision and robotics venues among others), though we did survey these venues as well.

| Venue | Desiderata |
| --- | --- |
| ACL, EMNLP, NAACL, LREC ... | accuracy, bias, environmental impact, explainability, fairness, interpretability, linguistic plausibility, robustness sample efficiency, toxicity, training efficiency |
| SIGIR | accuracy, bias, explainability, fairness, inference efficiency, privacy, security, user experience/interaction |
| NeurIPS, ICML, ICLR, ... | accuracy, fairness, interpretability, privacy, robustness, sample efficiency, theoretical guarantees, training efficiency uncertainty/calibration, user experience/interaction |
| AAAI | accountability, accuracy, bias, causality, creativity, emotional intelligence, explainability, fairness, interpretability memory efficiency, morality, privacy, robustness, sample efficiency, security, theoretical guarantees, transparency trustworthiness, uncertainty/calibration, user experience/interaction |
| COLT, UAI, AISTATS | accuracy, causality, fairness, memory efficiency, privacy, sample efficiency, theoretical guarantees, training efficiency |
| The Web Conference (WWW), ICWSM | accessibility, accountability, accuracy, bias, credibility/provenance, fairness, inference efficiency, legality, privacy, reliability robustness, security, transparency, trustworthiness, user experience/interaction |
| FAccT | causality, explainability, fairness, interpretability, legality, oversight, participatory design, privacy, security transparency, user experience/interaction |
| WSDM | accountability, accuracy, credibility/provenance, explainability, fairness, inference efficiency, interpretability privacy, robustness, toxicity, transparency, trustworthiness, user experience/interaction |
| KDD | accuracy, explainability, fairness, inference efficiency, interpretability, maintainability, memory efficiency, privacy robustness, training efficiency |
| Union | accessibility, accountability, accuracy, bias, causality, creativity, credibility/provenance, emotional intelligence environmental impact, explainability, fairness, inference efficiency, interpretability, legality linguistic plausibility, maintainability, memory efficiency, morality, oversight, participatory design, privacy reliability, robustness, sample efficiency, security, theoretical guarantees, toxicity, training efficiency transparency, trustworthiness, uncertainty/calibration, user experience/interaction |

Table 2: Enumeration of desiderata. To enumerate the space of desiderata, we first compile a list of venues from [https://aideadlin.es/](https://aideadlin.es/). For each venue, we enumerate desiderata that are well-studied in that community.

| Category | Desiderata |
| --- | --- |
| Requires knowledge of how model was created | causality, environmental impact, linguistic plausibility, memory efficiency, participatory design, privacy sample efficiency, training efficiency, theoretical guarantees |
| Requires the model have specific structure | credibility/provenance, explainability |
| Requires more than blackbox access | interpretability |
| Require knowledge about the broader system | maintainability, reliability, security, transparency |
| Requires knowledge about the broader social context | accessibility, accountability, creativity, emotional intelligence, legality, morality, oversight trustworthiness, user experience/interaction |
| Satisfies our conditions (i.e. none of the above) | accuracy, bias, fairness, inference efficiency, robustness, toxicity, uncertainty/calibration |

Table 3: Taxonomy of desiderata. To taxonomize the space of desiderata, we categorize each desideratum based on the requirements needed to properly measure it.

## Links

- Topic: [HELM scenarios and metrics](/topics/helm-scenarios-and-metrics.md)
- Continues in: [4.1 Taxonomy (part 2)](/papers/helm/4-1-taxonomy-part-2.md)
- Parent section: [4 General metrics](/papers/helm/4-general-metrics.md)
- Previous section: [4 General metrics](/papers/helm/4-general-metrics.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
