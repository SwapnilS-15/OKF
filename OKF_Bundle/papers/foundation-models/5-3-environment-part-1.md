---
type: Paper Section
title: "5.3 Environment (part 1 of 5)"
description: "Foundation Models report, 5 SOCIETY › 5.3 Environment (part 1 of 5), pp. 140–141."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["5 SOCIETY", "5.3 Environment"]
pages: [140, 141]
part: [1, 5]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=140"
    title: "On the Opportunities and Risks of Foundation Models, pp. 140–141"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.3 Environment (part 1 of 5)

*On the Opportunities and Risks of Foundation Models › 5 SOCIETY › 5.3 Environment · pp. 140–141*

[p. 140]

Authors: Peter Henderson, Lauren Gillespie, Dan Jurafsky

Fig. 26. A visualization of a cost-benefit analysis for deploying a foundation model. The total value of a model can be approximated by first considering the net positive social benefits of the model, as well as any environmental benefits. Then, we subtract the negative energy costs to train and deploy the model, the social cost of the carbon emitted to train the model, and the secondary environmental effects. If the net costs outweigh the benefits, then foundation model developers and large-scale deployers should consider harm reduction strategies. This could include deploying a more efficient model or not deploying the model at all.

Foundation models can potentially lead to many social and environmental benefits, for example in legal domains (§3.2: law), healthcare (§3.1: healthcare), or even tackling climate change [Rolnick et al. 2019]. But because of their scale, they themselves can negatively impact the environment through increased carbon emissions if model creators are not careful [Strubell et al. 2019; Lottick et al. 2019; Schwartz et al. 2019; Lacoste et al. 2019; Cao et al. 2020; Henderson et al. 2020; Bender et al. 2021; Patterson et al. 2021; Lannelongue et al. 2021; Parcollet and Ravanelli 2021]. Addressing such emissions is an imperative: current forecasts show that climate change is occurring more rapidly than previously thought [Masson-Delmotte et al. 2021].

To understand where such emissions can occur in foundation models, we consider their lifecycle. First, they are trained on vast amounts of data, possibly for up to months of time and often distributed across hundreds to thousands of GPUs. Afterwards, they may be adapted to new domains or perhaps distilled into smaller models. All of this can be considered part of the training regime. Models used purely for research may not move beyond these steps. After models have been adapted and/or distilled, they might move on to be deployed into production. At this point many rounds of inference will run through the model until a new model is trained and the cycle repeats.

Each one of these steps has the potential to utilize large amounts of energy and can contribute to carbon emissions. Foundation models can generate large, one-time energy costs and carbon emissions during the initial training phase. For example, the amount of emissions from training one BERT-base model, under some conditions, would only be offset by 40 trees grown for 10 years. And if deployed at scale, foundation models can require substantial energy to service millions of requests — translating to large carbon emissions if nonrenewable resources are used.

102Strubell et al. [2019] calculate carbon emissions for training BERT on an average energy grid in the U.S. and we use [https://www.epa.gov/energy/greenhouse-gas-equivalencies-calculator](https://www.epa.gov/energy/greenhouse-gas-equivalencies-calculator) to convert that to equivalent emissions in other domains. We note that this number can vary depending on the energy grid and other considerations [Henderson et al. 2020; Patterson et al. 2021].

103For example, transformers are already used at scale for search both at Microsoft and Google. See [https://www.blog.google/products/search/search-language-understanding-bert/](https://www.blog.google/products/search/search-language-understanding-bert/) and [https://azure.microsoft.com/en-us/blog/microsoft-makes-it-easier-to-build-popular-language-representation-model-bert-at-large-scale/.](https://azure.microsoft.com/en-us/blog/microsoft-makes-it-easier-to-build-popular-language-representation-model-bert-at-large-scale/)

[p. 141]

Therefore, the environmental impacts of certain design decisions for both training and deploying foundation models can be substantial. Even seemingly minuscule decisions, like reducing the number of layers a model has, may lead to significant environmental cost reductions at scale. For example, based on calculations from Henderson et al. [2020], a slightly more energy efficient translation model deployed at the scale of a commercial translation service could save between 78 kgCO2eq and 12,768 kgCO2eq of carbon emissions per day depending on the energy grid used. This is roughly equivalent to the carbon sequestered by 1 to 211 trees grown for 10 years, or the carbon sequestered by .35 to 57.4 acres of forest in one year. Thus the design, deployment, and post-deployment monitoring of foundation models should adequately reflect these risks.

## Links

- Topic: [Efficiency](/topics/efficiency.md)
- Topic: [Environmental impact](/topics/environmental-impact.md)
- Continues in: [5.3 Environment (part 2)](/papers/foundation-models/5-3-environment-part-2.md)
- Parent section: [5 SOCIETY](/papers/foundation-models/5-society.md)
- Subsection: [5.3.3 Carbon/energy impacts should be systematically reported.](/papers/foundation-models/5-3-3-carbon-energy-impacts-should-be-systematically-re.md)
- Previous section: [5.2.1 Foundation models will be misused for harmful purposes.](/papers/foundation-models/5-2-1-foundation-models-will-be-misused-for-harmful-pur-part-3.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
