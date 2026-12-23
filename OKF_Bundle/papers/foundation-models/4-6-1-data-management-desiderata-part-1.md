---
type: Paper Section
title: "4.6.1 Data Management Desiderata. (part 1 of 2)"
description: "Foundation Models report, 4 TECHNOLOGY › 4.6 Data › 4.6.1 Data Management Desiderata. (part 1 of 2), pp. 101–102."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.6 Data", "4.6.1 Data Management Desiderata."]
pages: [101, 102]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=101"
    title: "On the Opportunities and Risks of Foundation Models, pp. 101–102"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.6.1 Data Management Desiderata. (part 1 of 2)

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.6 Data › 4.6.1 Data Management Desiderata. · pp. 101–102*

[p. 101]

Current practices in foundation model development are generally ad-hoc across the entire lifecycle from data curation and data documentation to model monitoring and patching [Gebru et al. 2018; Bandy and Vincent 2021; Bender and Friedman 2018]. Research in the data management community has shown that well-defined data management platforms facilitate ML model development at scale through data ingestion, data versioning, data provenance, efficient analysis, and model monitoring [Hellerstein and Stonebraker 2005; Agrawal et al. 2019; Vartak et al. 2016; Ikeda and Widom 2010]. Taking inspiration from the data management community, we consider core desiderata when building a holistic data management platform for foundation models.

(1) **Scalability.** Foundation models are being trained on increasingly massive quantities of data [Kaplan et al. 2020] with the WuDao 2.0 model being trained on 4.9 TB of multi-modal data. This scale is expected to increase as most recent models are trained largely on public

64VIS, CHI, SIGGRAPH are a few communities that research interactive data analytics methods and systems. Software systems and libraries such as Pandas, Matplotlib, and Seaborn also aid users in interactive exploration.

65Feature stores like Michelangelo also support end-to-end ML model building [https://eng.uber.com/michelangelo-machine-learning-platform/.](https://eng.uber.com/michelangelo-machine-learning-platform/)

66https://www.scmp.com/tech/tech-war/article/3135764/us-china-tech-war-beijing-funded-ai-researchers-surpass-google-and

[p. 102]

facing datasets. Public data represents an extremely small fraction of data compared to the petabytes of business and personal data collected every day and used in industrial foundation model pipelines [Marr 2017]. There is therefore a growing need for highly scalable techniques that can handle multi-modal foundation model datasets.

(2) **Data integration.** Recent work using foundation models demonstrates that leveraging integrated structured and unstructured data can help models better generalize to rare concepts [Orr et al. 2020] and improve factual knowledge recall [Orr et al. 2020; Logeswaran et al. 2019; Zhang et al. 2019a; Peters et al. 2019; Poerner et al. 2020]. Despite these recent successes, integrating datasets for foundation models remains a challenge. Many works use unstructured text data with structured entity knowledge or image data [Antol et al. 2015].

There is a growing need to integrate datasets across diverse modalities such as text, video, eye-tracking [Hollenstein et al. 2020], and robotic simulations [Lynch and Sermanet 2021] (see §2.3: robotics). We need data-integration solutions that can be applied at an industrial scale to multiple modalities and to multiple domains, such as government, business, and science.

(3) **Privacy and governance controls.** The training data used for foundation models may risk the violation of the privacy of data subjects; their data may be disclosed, collected, or used without their consent [Jo and Gebru 2020] or outside the context for which consent was originally given. The issue of consent and use is especially relevant for foundation models where downstream applications cannot always be anticipated. As explained in §5.4: legality, these issues are compounded with the prevalence of web scraped datasets for foundation model training. As there are still open legal questions about how web-crawled data will be governed and copyrighted, the consequences of using web data remain unclear to foundation model providers in the public and private sector. We need tooling to help foundation model providers adapt to emerging regulations and guidelines to ensure safe and responsible data management.

(4) **Understanding data quality.** Data quality impacts model performance [Lee et al. 2021b]; however, toolkits or methods to systematically and scalably understand the training data and relevant data subsets are still in their infancy. The data creation process can be messy, and the data can contain different types of biases [Blodgett et al. 2020; Bender et al. 2021] (see §5.1: fairness) and consist of poisoned, false, or duplicated information [Chang et al. 2020; Carlini and Terzis 2021; Buchanan et al. 2021; Lee et al. 2021b]. Data is also continuously updated and refined [Kiela et al. 2021] and may have emergent entities [Fetahu et al. 2015], distribution shift [Chen et al. 2021a], and concept meaning shift [Kenter et al. 2015; Lazaridou et al. 2021]. Further, once deployed, foundation models may present undesirable behavior on critical, fine-grained sub-populations of data that foundation model providers need to detect and mitigate [Goel et al. 2021; Hohman et al. 2018; Ré et al. 2019; Oakden-Rayner et al. 2019].

## Links

- Continues in: [4.6.1 Data Management Desiderata. (part 2)](/papers/foundation-models/4-6-1-data-management-desiderata-part-2.md)
- Parent section: [4.6 Data](/papers/foundation-models/4-6-data.md)
- Previous section: [4.6 Data](/papers/foundation-models/4-6-data.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
