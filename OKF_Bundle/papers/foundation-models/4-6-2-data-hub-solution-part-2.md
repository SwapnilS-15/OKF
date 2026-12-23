---
type: Paper Section
title: "4.6.2 Data Hub Solution. (part 2 of 2)"
description: "Foundation Models report, 4 TECHNOLOGY › 4.6 Data › 4.6.2 Data Hub Solution. (part 2 of 2), p. 104."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.6 Data", "4.6.2 Data Hub Solution."]
pages: [104, 104]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=104"
    title: "On the Opportunities and Risks of Foundation Models, p. 104"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.6.2 Data Hub Solution. (part 2 of 2)

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.6 Data › 4.6.2 Data Hub Solution. · p. 104*

[p. 104]

understand a user’s current dataset and its impact on model behavior [Hohman et al. 2020]. Furthermore, these systems can allow end-to-end foundation model monitoring by incorporating model performance through recent work on slice (sub-population) finding [Chung et al. 2019], model validation on relevant subsets [Goel et al. 2021; Ribeiro et al. 2020], and data valuation [Ghorbani and Zou 2019]. Recent works also present methods that use the model to detect which subpopulations of data contribute the most to a given output to further aid model debugging [Keskar et al. 2019].

Once users can monitor model behavior—especially on rare, yet critical sub-populations—, the hub should provide methods and guidance for users to maintain models by correcting model errors. Although “model patching” [Goel et al. 2020a] is still an open problem, the work of [Orr et al. 2020] provides a first description of using data engineering to maintain a production self-supervised system that corrected for undesirable behavior through changes to the data, not model. We believe the data hub will need to support interfaces for users to inject targeted data modifications for model maintenance.

We also acknowledge that data curation and exploration are not performed in isolation, and believe the data hub should support a community around sharing useful metrics and analysis pipelines. Inspired by similar community sharing platforms like Hugging Face’s ModelHub or Tableau Public’s visualization sharing platform, we want users to share insights about foundation model training data.

**Open questions.** Although our described data hub is inspired by existing toolkits and solutions, we do not believe they are all ready for the challenges of foundation models. In particular, some open questions revolving around designing a data hub are:

• How should we support data versioning so datasets can be updated while maintaining old versions for reproducibility [Agrawal et al. 2019]? Once models are deployed and error buckets are identified, datasets may need to be updated to include more examples from these error buckets. How should these new, targeted examples be collected?

• As described in §4.2: training, we imagine fewer models will be trained from scratch and more will be fine-tuned. How do we support provenance or lineage information to understand where the original data came from, while maintaining subject privacy [Chen et al. 2015a]?

• In the public sector, a data hub may be organized and run by an open-source community of individuals consisting of data curators and foundation model providers. In this setting, answers to questions such as who stores the data? who pays for any compute? who is liable if licensing is violated? are particularly murky. How can the data hub provide that right tooling so that once answers to such questions are resolved, they can be operationalized with ease?

• What is the right set of statistics over the data to provide adequate documentation, without being too costly or difficult to obtain?

• How can a data hub support targeted data modifications such as augmentation [Ma 2019; Shorten and Khoshgoftaar 2019] or data programming [Ratner et al. 2017]?

• How can monitoring toolkits better detect when a foundation model needs to be updated due to poor performance on dynamically changing evaluation data?

Our vision for a data hub is not complete or fully detailed. However, we present initial thoughts on data challenges, and one solution to prompt thinking for how to improve data management for the foundation model lifecycle.

75Examples of data-focused interactive toolkits include [https://www.tableau.com/](https://www.tableau.com/) and [https://www.paxata.com/.](https://www.paxata.com/)

76https://huggingface.co/models

77https://public.tableau.com/en-us/s/about

## Links

- Previous part: [4.6.2 Data Hub Solution. (part 1)](/papers/foundation-models/4-6-2-data-hub-solution-part-1.md)
- Next section: [4.7 Security and privacy](/papers/foundation-models/4-7-security-and-privacy.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
