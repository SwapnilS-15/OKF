---
type: Paper Section
title: "5.1.3 Sources. (part 1 of 2)"
description: "Foundation Models report, 5 SOCIETY › 5.1 Inequity and fairness › 5.1.3 Sources. (part 1 of 2), pp. 132–133."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["5 SOCIETY", "5.1 Inequity and fairness", "5.1.3 Sources."]
pages: [132, 133]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=132"
    title: "On the Opportunities and Risks of Foundation Models, pp. 132–133"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.1.3 Sources. (part 1 of 2)

*On the Opportunities and Risks of Foundation Models › 5 SOCIETY › 5.1 Inequity and fairness › 5.1.3 Sources. · pp. 132–133*

[p. 132]

In order to fully characterize and properly intervene on the harms of foundation models, we must be able to trace their source to the properties of the foundation model and the adaptation process, and further decompose to the roles of individual sources of biases [Friedman and Nissenbaum 1996]. Source tracing is vital for attributing ethical and legal responsibility for experienced harm, though attribution will require novel technical research that foregrounds matters such as causality [Pearl 2000] and influence [Koh and Liang 2017].

**Data.** Data of several types shapes the behavior of applications, and the associated extrinsic harms, based on foundation models: the training data used to train the foundation model, the adaptation data used to adapt the foundation model, and test-time user data/interaction. For all of these data sources, the properties of the data (e.g., toxicity and hate speech [Henderson et al. 2017], abusive language [Waseem et al. 2017], microaggressions [Breitfeller et al. 2019], stereotypes [Voigt et al. 2018]) will manifest in the biases of the foundation model (and its adapted derivatives). Since the training data is the key data source that determines the foundation model and the associated intrinsic biases, we focus on the training data here. At present, the relationship between the training data, along with associated data practices (e.g., data curation, data selection, and data weighting [Paullada et al. 2020; Bender et al. 2021; Rogers 2021]) and the intrinsic biases acquired by the foundation model remains unclear; future work is critically needed to clarify this relationship. Since foundation models generally require training data of immense scale, which poses clear challenges not only to its documentation [Bender et al. 2021] but also comprehensive scientific exploration to

91In adaptation, which involves labelled task-specific data, biases in the choices of the label space [Crawford 2021] and biases in the annotators who label that data [Geva et al. 2019; Sap et al. 2019] can also contribute to extrinsic harms experienced by users.

[p. 133]

articulate the relationship of data biases and model biases, we anticipate new protocols are required to address this scale. Establishing scaling laws for bias, akin to those for accuracy metrics [Kaplan et al. 2020; Henighan et al. 2020], may enable systematic study at smaller scales to inform data practices at larger scales.

**Modeling.** Modeling decisions (e.g., training objective (§4.2: training), model architecture (§4.1: modeling), adaptation method (§4.3: adaptation)) influence the biases in foundation models and their derivatives, thereby affecting the experienced extrinsic harms. Existing work demonstrates that foundation models amplify training data biases, extending trends seen for machine learning and deep learning models [Zhao et al. 2017; Wang et al. 2019d; Jia et al. 2020; Hashimoto et al. 2018], though much still remains unclear about what and how model properties are responsible for this bias amplification. Further, given that applying foundation models directly may be infeasible (due to their scale), efforts to compress these models or make them more efficient also appear to amplify bias [Hooker et al. 2020; Renduchintala et al. 2021]. Amplification may also be exacerbated by feedback loops, in which foundation models modify societal behavior and induce sociological changes, which modifies subsequent training data; feedback effects of this form tend to exacerbate inequity in other ML applications [Lum and Isaac 2016; Ensign et al. 2018; Hashimoto et al. 2018]. Beyond the explicit decisions made in training and applying foundation models, community values [Birhane et al. 2020] and norms (§5.6: ethics) both indirectly and implicitly [Liu et al. 2021b] shape decision-making in building models. As a result, measuring biases in conjunction with work introducing foundation models [e.g., Brown et al. 2020] and in standard benchmarks [Friedman and Nissenbaum 1996, §4.4: evaluation], as well as conducting user studies with diverse user groups to document experienced harm, are steps towards ensuring that best practices actively emphasize the consideration of bias and inequity.

## Links

- Topic: [Fairness](/topics/fairness.md)
- Continues in: [5.1.3 Sources. (part 2)](/papers/foundation-models/5-1-3-sources-part-2.md)
- Parent section: [5.1 Inequity and fairness](/papers/foundation-models/5-1-inequity-and-fairness.md)
- Previous section: [5.1.2 Harms.](/papers/foundation-models/5-1-2-harms-part-2.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
