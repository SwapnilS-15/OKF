---
type: Paper Section
title: "5.1.4 Interventions and recourse. (part 1 of 2)"
description: "Foundation Models report, 5 SOCIETY › 5.1 Inequity and fairness › 5.1.4 Interventions and recourse. (part 1 of 2), pp. 133–134."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["5 SOCIETY", "5.1 Inequity and fairness", "5.1.4 Interventions and recourse."]
pages: [133, 134]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=133"
    title: "On the Opportunities and Risks of Foundation Models, pp. 133–134"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.1.4 Interventions and recourse. (part 1 of 2)

*On the Opportunities and Risks of Foundation Models › 5 SOCIETY › 5.1 Inequity and fairness › 5.1.4 Interventions and recourse. · pp. 133–134*

[p. 133]

Addressing, mitigating, and rectifying the inequities associated with technology requires integrating social and technical methodologies [Abebe et al. 2020]. For foundation models specifically, we consider both proactive methods, which change how models are developed and deployed to prophylactically reduce harm, as well as reactive methods, which respond to harm and make changes for the future. At its core, the abstraction of foundation models complicates both aspects: knowing if interventions at the level of the foundation level are successful in reducing harm requires downstream observations at the level of specific deployed applications and recourse in the event

92We note that diversity, both with respect to disciplinary backgrounds and demographic identities, is of fundamental importance in these high-impact decision-making settings for reasons well beyond the potential improved recognition of fairness-related harms.

[p. 134]

of harm requires upstream propagation of both feedback and accountability to foundation model providers.

**Intervention.** General principles that govern intervention on technological systems apply to the foundation model setting: identifying which sources are most responsible for bias or harm provides the evidence required for targeted action. For example, the urgency of calls for improved diversity in the teams that design, produce, and control technology (e.g., foundation models) and their applications [Longino 1990; Harding 2015; Nielsen et al. 2017; O’Connor et al. 2019; Hofstra et al. 2020; Katell et al. 2020] is further intensified if the lack of diversity is shown to relate to harm [Caswell et al. 2021]. In addition, transparent documentation [e.g., Gebru et al. 2018; Bender and Friedman 2018; Mitchell et al. 2019] and auditing [e.g., Raji and Buolamwini 2019] are similarly critical in providing the impetus for intervention and change [Burrell 2016; Lipton 2018; Creel 2020; Raji et al. 2020; Wilson et al. 2021]. The scale of foundation models, as well as the specifics of their accessibility, introduce new challenges for existing protocols for documentation and auditing that we discuss further in §5.6: ethics.

To date, many of the interventions considered for reducing the inequitable impact of technology, including in the foundation model regime, are methods for technical mitigation that center the data (to obviate reflecting inequities or biases) and modelling decisions (to avoid amplifying data biases) involved. Of specific importance in the foundation model regime is recognizing that these mitigation approaches may target different steps in the pipeline such as the training data [e.g., Lu et al. 2020], modelling objectives [e.g., Zhao et al. 2018]), and adaptation methods and test-time use [e.g., Park et al. 2018; Zhao et al. 2019]. As a result, different approaches may not only be more or less effective, but require action from different entities (e.g., foundation model providers vs. application developers) and more or less intensively affect the expensive training process for these models (e.g., changing the process of creating a foundation model vs. altering it post hoc). Technical intervention of this form may also target different goals: some interventions, such as changing the training data, aims to reduce intrinsic bias. On the other hand, most work on mitigation in algorithmic/ML fairness instead considers reducing outcome disparities in terms of model behavior, i.e., the outputs of downstream systems that more directly relate to extrinsic harm. Technical mitigation of all forms at present is severely limited: methods that measure or combat intrinsic bias are brittle or ineffectual [Gonen and Goldberg 2019; Ethayarajh et al. 2019; Bommasani et al. 2020; Zhou et al. 2021b; Antoniak and Mimno 2021], methods that measure or combat extrinsic outcome disparities may not align with stakeholder goals [Saha et al. 2020], and there is some evidence to suggest certain types of technical intervention may be simultaneously unsatisfiable [Corbett-Davies and Goel 2018; Kleinberg et al. 2017], impossible [Lechner et al. 2021], or may even exacerbate inequity [Xu et al. 2021]. In spite of this state of affairs, we continue to believe technical methods will still play an instrumental role in addressing the harms that arise in the foundation model regime; in general, we advocate for transparency, especially given that technical mitigation methods may not be able to achieve the intended goals. More broadly, claims of bias and bias mitigation must be made carefully to clearly communicate the status quo to various stakeholders with differing expertise (e.g., application developers building on top of foundation models and policymakers regulating the technology; [Nissim et al. 2020]).

## Links

- Topic: [Fairness](/topics/fairness.md)
- Continues in: [5.1.4 Interventions and recourse. (part 2)](/papers/foundation-models/5-1-4-interventions-and-recourse-part-2.md)
- Parent section: [5.1 Inequity and fairness](/papers/foundation-models/5-1-inequity-and-fairness.md)
- Previous section: [5.1.3 Sources.](/papers/foundation-models/5-1-3-sources-part-2.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
