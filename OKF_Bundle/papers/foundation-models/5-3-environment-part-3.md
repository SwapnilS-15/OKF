---
type: Paper Section
title: "5.3 Environment (part 3 of 5)"
description: "Foundation Models report, 5 SOCIETY › 5.3 Environment (part 3 of 5), pp. 142–143."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["5 SOCIETY", "5.3 Environment"]
pages: [142, 143]
part: [3, 5]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=142"
    title: "On the Opportunities and Risks of Foundation Models, pp. 142–143"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.3 Environment (part 3 of 5)

*On the Opportunities and Risks of Foundation Models › 5 SOCIETY › 5.3 Environment · pp. 142–143*

[p. 142]

• distilling models and using distilled models (e.g., [Sanh et al. 2019]),

• and utilizing other optimization strategies that will reduce energy costs (see more discussion in §4.5: systems).

Maintainers of open source projects and cloud compute should strive to set their default settings to the most efficient possible, since “green defaults” are known to be the most effective mitigation strategies (see discussion in [Henderson et al. 2020]). Other mitigation strategies can be found in recent literature [Strubell et al. 2019; Lacoste et al. 2019; Schwartz et al. 2019; Henderson et al. 2020]. We also note that reducing and mitigating energy usage also has the added benefit of making models more accessible to those with limited compute access (see §5.6: ethics for more discussion).

However, when a model is mainly used for inference, e.g., deployed in a production application, it often cannot be moved to a less carbon-intensive energy grid for low-latency applications. In addition to using the mitigation strategies specified above, in this case it is important to weigh the benefits of the proposed foundation model versus a more energy efficient alternative. We discuss this further in the subsequent section.

5.3.2 Costs and benefits should be assessed before using foundation models.

After taking as many steps as possible towards mitigation (or where mitigation is not possible), it is vital to assess the required size of a foundation model — or whether a foundation model should be used at all. This cost-benefit analysis should consider:

(1) Is the social cost and environmental cost from deploying the foundation model greater than the social benefit of the model?

(2) Would another, computationally simpler and cheaper approach achieve comparable social benefit (e.g., a much more efficient foundation model, or perhaps simple baseline)?

A simplified scheme for assessing this trade-off considers the overall impact of a model 𝑀 as:

106Notably, California now regulates computers with inefficient GPUs for this reason, requiring that they stay below 30-100 kWhs/year, depending on the manufacturing date and computer type. See Sections 1601-1608 of California’s Appliance Efficiency Regulations (Title 20).

[p. 143]

Figure 26 represents this equation and the costs and benefits that may enter each variable. Here, 𝑀 is the model and 𝑆 is the net social benefit, as well as environmental benefit, in dollars. 𝑆 can be increased by improving healthcare, access to justice, decreasing poverty, improving environmental monitoring, aiding ecosystem conservation efforts, and so on.

𝐶 is the social cost of carbon from energy use. This represents the future harm to society from the carbon released as a present-day monetary value. The upper bound U.S. Environmental Protection Agency (EPA) estimate from 2017 for the social cost of carbon was \$105 (in 2007 U.S. dollars) per metric ton of CO2 emitted.

𝐸 is the energy cost of the model. For example, in April 2021, the average U.S. residential energy cost was about \$0.1376 per kWh. Added to this variable could be the costs from increased strain on the energy grid. For example, a recent study suggested that the cost per energy grid interruption event, normalized by average demand, could be as high as \$15.9 per average kW [Sullivan et al. 2015].

𝑂 is the social cost of other second order environmental effects. This could include:

• The compounding carbon impacts from increased chip demand and chip production [Gupta et al. 2021a].

• Other environmental impacts of chip manufacturing, like the creation of toxic waste sites in Silicon Valley, whose health effects are unequally distributed to socially vulnerable populations [Stewart et al. 2014], or pollution from manufacturing in Taiwan that has been linked to chronic health problems [Tu and Lee 2009; Lin et al. 2016].

• The compounding effects of climate change that are not already included in the SCC model. For example, these effects could include accelerated desertification [Huang et al. 2016], rapid ecosystem changes that put many species at risk of extinction [Urban 2015], and increased carbon emissions due to melting permafrost [Schuur et al. 2015].

• Unnecessary strain on chip production capacities. Recent chip shortages have led to work stoppages in automobile manufacturing. There is no evidence to suggest that increasing demand for ML-optimized chips led to this shortage. But such considerations fall into second order effects, where researchers might weigh whether the risks, however slight, of contributing to such negative impacts are worth using or deploying a large model.

## Links

- Previous part: [5.3 Environment (part 2)](/papers/foundation-models/5-3-environment-part-2.md)
- Continues in: [5.3 Environment (part 4)](/papers/foundation-models/5-3-environment-part-4.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
