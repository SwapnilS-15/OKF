---
type: Paper Section
title: "5.6.1 Homogenization and scale. (part 1 of 2)"
description: "Foundation Models report, 5 SOCIETY › 5.6 Ethics of scale › 5.6.1 Homogenization and scale. (part 1 of 2), pp. 152–153."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["5 SOCIETY", "5.6 Ethics of scale", "5.6.1 Homogenization and scale."]
pages: [152, 153]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=152"
    title: "On the Opportunities and Risks of Foundation Models, pp. 152–153"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.6.1 Homogenization and scale. (part 1 of 2)

*On the Opportunities and Risks of Foundation Models › 5 SOCIETY › 5.6 Ethics of scale › 5.6.1 Homogenization and scale. · pp. 152–153*

[p. 152]

If the same model is used across a variety of domains with minimal adaptation, the strengths, weaknesses, biases, and idiosyncrasies of the original model will be amplified (§5.1: fairness). This is true of the widespread adoption and reliance on any standardized technology. Similar to how a failure in the manufacturing of a part used in many cars or airplanes could have widespread and severe consequences across sectors, a bias or failure of service intrinsic to a foundation model could ripple outwards. However, the current uninterpretability (§4.11: interpretability) of foundation models and their task-agnostic training makes predicting, understanding, and addressing these weaknesses challenging. If, as seems likely, foundation models become widely adopted, foundation model developers bear greater responsibilities of care than standard model developers, as their choices in design and deployment have widespread implications [Arendt 1987].

The defining feature of foundation models — their capacity to be usefully adapted for a multiplicity of tasks — is what makes them likely to be widely adopted for a vast range of socially consequential tasks. In contrast to the current distributed and varied model of decision making, employing many adaptations of the same foundation model for multiple automated decision-making tasks means that decision subjects may face a more homogeneous set of judgments rooted in the underlying foundation model.

This algorithmic monoculture [Kleinberg and Raghavan 2021] could lead to consistent and arbitrary rejection, mis-classification, or ill-treatment of individual decision subjects [Gandy 2021]. We will call this homogenization [Creel and Hellman 2021]. For example, §4.6.2: data-solutions discusses data quality issues that lead to undesirable behavior on subpopulations of data, where subpopulations can be produced by any filter that stratifies the data, including by social group (see related discussions in §4.11.1: interpretability-behavior and §4.8.1: robustness-advantages). Until improvements are made in data quality tooling (§4.6.2: data-solutions) and the ability to identify slices of data on which the model under-performs [Chung et al. 2019; Goel et al. 2021], a foundation model might consistently fail to provide accurate information or services to a subgroup of people (see also §4.8: robustness.

Homogenization has the potential to amplify bias; to standardize bias, compounding injustices rather than distributing them; and to amplify arbitrary exclusion [Creel and Hellman 2021; Gandy 2021]. For example, Zhou et al. [2021a] have argued that BERT encodes an Anglocentric similarity metric by default, one that could be harmful if applied across contexts where foundation models are applied. The application of foundation models across domains has the potential to act as an epistemically and culturally homogenizing force, spreading one implicit perspective, often a socially dominant one, across multiple domains of application.

Existing trends in standardization of training corpora are likely to be exacerbated in foundation models due to the massive scale of both unlabeled and labeled data needed. To the extent that models

[p. 153]

train on similar data, they are likely to acquire similar patterns of behavior, biases (§5.1.3: fairnesssources), and errors. Previous high-effort data curation and labeling efforts such as ImageNet have standardized training corpora. In doing so, they have also standardized errors: models trained on ImageNet often rely on the same “spurious cues” and “shortcuts”, for example using background textures like green grass to predict foreground object classes such as cows [Geirhos et al. 2020; Hendrycks et al. 2021e]. Despite their increased robustness to many types of distribution shifts (§4.8.1: robustness-advantages), foundation models and other large models have been no less likely to learn spurious correlations (§4.8.2: robustness-challenges), and are therefore likely to learn similar errors if trained on the same datasets. Similar effects may arise due to the choice of publicly available unlabeled data. Many foundation models are trained on unlabeled corpora that are chosen for their convenience and accessibility, for example public internet data [Caswell et al. 2021], rather than their quality. However, publicly accessible data, whether labeled or unlabeled, is often outweighed by proprietary data in the training corpora of many proprietary foundation models, as discussed in [Marr 2017] and §4.6.1: data-desiderata. Therefore more research is needed on the extent to which training on similar data homogenizes correlations within foundation models and the extent to which this homogenization might cause uniform failures in adapted derivatives of the model (unless constraints are applied to eliminate the behavior during each adaptation, as discussed in §4.3.2: adaptation-usecases).

## Links

- Topic: [Explainability and interpretability](/topics/explainability-and-interpretability.md)
- Topic: [Homogenization](/topics/homogenization.md)
- Continues in: [5.6.1 Homogenization and scale. (part 2)](/papers/foundation-models/5-6-1-homogenization-and-scale-part-2.md)
- Parent section: [5.6 Ethics of scale](/papers/foundation-models/5-6-ethics-of-scale.md)
- Previous section: [5.6 Ethics of scale](/papers/foundation-models/5-6-ethics-of-scale.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
