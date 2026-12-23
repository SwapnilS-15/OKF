---
type: Paper Section
title: "5.3 Environment (part 4 of 5)"
description: "Foundation Models report, 5 SOCIETY › 5.3 Environment (part 4 of 5), pp. 143–144."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["5 SOCIETY", "5.3 Environment"]
pages: [143, 144]
part: [4, 5]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=143"
    title: "On the Opportunities and Risks of Foundation Models, pp. 143–144"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.3 Environment (part 4 of 5)

*On the Opportunities and Risks of Foundation Models › 5 SOCIETY › 5.3 Environment · pp. 143–144*

[p. 143]

It is important to consider in this analysis that the economic benefits and social costs of carbon could be distributed unequally across communities, with poorer communities being impacted more heavily by climate change and wealthier communities being benefited by a model [Bender et al. 2021]. As such, when conducting the Equation 7 analysis, one should consider the benefits and

107See [https://19january2017snapshot.epa.gov/climatechange/social-cost-carbon\_.html.](https://19january2017snapshot.epa.gov/climatechange/social-cost-carbon_.html) But note that the social cost of carbon can be a contentious metric [Stern and Stiglitz 2021]. By using a favorable discount factor, one can reduce carbon costs. As such, it can the calculation of this metric can vary across methodologies.

108https://www.eia.gov/electricity/monthly/epm\_table\_grapher.php?t=epmt\_5\_6\_a

109Like the social cost of carbon, calculation of these costs can fluctuate across modeling methodologies.

110https://www.reuters.com/business/autos-transportation/ford-shut-some-n-american-plants-few-weeks-chip-shortage-2021-06-30/

111Though recent reports have suggested that demand for datacenter chips have surpassed the gaming sector. See [https://www.nextplatform.com/2020/08/21/the-local-maxima-ascension-of-datacenter-at-nvidia/.](https://www.nextplatform.com/2020/08/21/the-local-maxima-ascension-of-datacenter-at-nvidia/)

112Like for other metrics described previously, there is uncertainty as to how these impacts might be calculated and attributed to models.

113See also, [https://www.un.org/sustainabledevelopment/blog/2016/10/report-inequalities-exacerbate-climate-impacts-on-poor/](https://www.un.org/sustainabledevelopment/blog/2016/10/report-inequalities-exacerbate-climate-impacts-on-poor/) and [https://blogs.imf.org/2020/12/02/how-artificial-intelligence-could-widen-the-gap-between-rich-and-poor-nations/.](https://blogs.imf.org/2020/12/02/how-artificial-intelligence-could-widen-the-gap-between-rich-and-poor-nations/)

[p. 144]

Fig. 27. A hypothetical example of amortized fine-tuning showing the point at which a foundation model

(in this case BERT Base) will have lower energy costs than a transformer model trained from scratch. We estimate the up-front energy cost for training BERT from Strubell et al. [2019], and cost for fine-tuning a downstream task from Chaudhary et al. [2020]. We compare against the linearly increasing cost of training a transformer from scratch, from Strubell et al. [2019]. If BERT is used for less than ∼80 tasks, the up-front energy costs are not recovered. After that point, BERT is more energy efficient than the model trained from scratch.

harms to society more broadly rather than for a given organization or country. In this case 𝑉 (𝑀) can be viewed as a distribution and should ideally be evenly distributed across the population. In cases where the distribution is highly uneven — for example where all the benefits fall to the model designer while all the harms fall to populations that will never benefit from the model — the designer should spend substantially more effort on mitigation before deploying the model.

There is, of course, some uncertainty in which methodology to use when valuing each component of Equation 7. Empirical estimates for many of these terms can range in multiple magnitudes depending on the data source and modeling choice for the phenomena, such as the different mechanisms for evaluating the social cost of carbon. And of course additional externalities, that may be difficult to quantify monetarily, will continue to need to be considered. The key takeaway of this cost-benefit analysis, however, is not the dollar valuation of each term in the equation, but rather the existence of and relative importance of each of these effects. Our goal is to provide a high-level framework for beginning to consider these trade-offs. Future research may give more guidance on how to quantify each of these values.

Finally, we note that these factors should also be evaluated over the lifetime of the model, not on a per-run basis. Consider an alternative baseline model that must be trained from scratch for every new task. The baseline may well require an expensive hyperparameter search to achieve equivalent performance on downstream tasks. In contrast, the foundation model places the brunt of the costs on the initial pretraining procedure, with fine-tuning perhaps being much simpler and more energy efficient. Over the lifetime of the foundation model, it could be more carbon efficient than the baseline (Figure 27). Even more efficient adaptation mechanisms could improve this amortization further (see §4.3: adaptation).

## Links

- Previous part: [5.3 Environment (part 3)](/papers/foundation-models/5-3-environment-part-3.md)
- Continues in: [5.3 Environment (part 5)](/papers/foundation-models/5-3-environment-part-5.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
