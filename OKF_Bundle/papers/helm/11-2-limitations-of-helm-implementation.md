---
type: Paper Section
title: "11.2 Limitations of HELM implementation"
description: "HELM, 11 Limitations and future work › 11.2 Limitations of HELM implementation, pp. 81–82."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["11 Limitations and future work", "11.2 Limitations of HELM implementation"]
pages: [81, 82]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=81"
    title: "Holistic Evaluation of Language Models, pp. 81–82"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 11.2 Limitations of HELM implementation

*Holistic Evaluation of Language Models › 11 Limitations and future work › 11.2 Limitations of HELM implementation · pp. 81–82*

[p. 81]

For our implementation, we see the main limitation as the lack of coverage of what is missing. In fact, beyond what we discuss in §11: limitations, we emphasize our holistic approach generalizes to the evaluation of any foundation model: in future work, we can imagine specifying both taxonomies and concrete benchmarks for forms of natural language beyond text (e.g. sign, speech), and data modalities even beyond natural language (e.g. images, code, videos, proteins) as in Tamkin et al. (2021; 2022). More generally, we highlight our assumption of/evidence for the validity and reliability of our scenarios and metrics.

**Validity and reliability.** Many datasets can instantiate a scenario (i.e. agree in task and domain), but differ enormously in the extend to which results reported on those datasets are useful. In the parlance of measurement modeling (Loevinger, 1957; Messick, 1987; 1988; Jackman, 2008; Liao et al., 2021; Jacobs & Wallach, 2021), we would like results we report to be valid (i.e. reflect the underlying construct such as summarization of legal documents). While all the datasets we use were introduced in works with some process

84We note that there are other important limitations (e.g. what is missing) that we have already discussed.

[p. 82]

for quality assurance, and the datasets we introduce similarly have some process for quality assurance, we note no unified standard has been set to ensure all datasets are sufficiently valid. Consequently, the quality and useful of our benchmark is contingent on this assumption: we encourage future work to interrogate the validity of our datasets and to introduce protocols to help ensure the validity of future datasets. Since benchmarks incentivize future work to build models that improve on the benchmark, validity is especially critical in light of the oft-cited Strathern’s Law (Strathern, 1997) — “When a measure becomes a target, it ceases to be a good measure” (also see Goodhart, 1984; Linzen, 2020; Bowman & Dahl, 2021).

Further, in addition to validity, measurement modeling and other approaches for measure design emphasize the reliability of a measure (i.e. the measure should not be overly sensitive to undesired sources of variation such as properties of the specific annotators who labelled data). Akin to validity, we lack uniform evidence for the reliability of our measurement. In particular, we highlight the importance of significance testing for making meaningful comparisons given we only run 3 random seeds (due to cost) for selecting in-context examples and we evaluate on 1000 instances instead of the full validation/test set for a given dataset. That is, both of these settings for our evaluation may render some of our claims statistically insignificant; we encourage future work to consider how to better address significance given the scale of this evaluation.

## Links

- Parent section: [11 Limitations and future work](/papers/helm/11-limitations-and-future-work.md)
- Previous section: [11.1 Limitations of results](/papers/helm/11-1-limitations-of-results.md)
- Next section: [11.3 Limitations of HELM design](/papers/helm/11-3-limitations-of-helm-design.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
