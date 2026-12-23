---
type: Paper Section
title: "3.2.1 Opportunities in law. (part 1 of 3)"
description: "Foundation Models report, 3 APPLICATIONS › 3.2 Law › 3.2.1 Opportunities in law. (part 1 of 3), pp. 60–61."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["3 APPLICATIONS", "3.2 Law", "3.2.1 Opportunities in law."]
pages: [60, 61]
part: [1, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=60"
    title: "On the Opportunities and Risks of Foundation Models, pp. 60–61"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 3.2.1 Opportunities in law. (part 1 of 3)

*On the Opportunities and Risks of Foundation Models › 3 APPLICATIONS › 3.2 Law › 3.2.1 Opportunities in law. · pp. 60–61*

[p. 60]

Legal applications can range from the use of machine learning in government contexts [Engstrom et al. 2020; Coglianese and Ben Dor 2020; Re and Solow-Niederman 2019] to aiding lawyers in their provision of legal services [Zheng et al. 2021; Huang et al. 2021b; Ostendorff et al. 2021; Vold and Conrad 2021]. We note that prior work has also surveyed machine learning-assisted legal tasks in text-based domains [Zhong et al. 2020; Chalkidis et al. 2020], although it has been noted that recent legal AI research has focused on geographic regions outside of the U.S. [Zheng et al. 2021]. While many of the topics we discuss here may be applicable to different legal systems, due to the expertise of our team we focus primarily on the U.S. In particular, we concentrate on three broad categories of legal applications that may benefit from foundation models in the U.S. legal system: private law or civil justice (claims between private individuals, arising out of, for instance, contracts, property or torts), criminal law (i.e., the prosecution of individuals for criminal behavior), and (non-criminal) public law (e.g., the regulation of private behavior by government agencies).

**Civil law.** In U.S. civil proceedings, parties must typically find and pay attorneys to be represented. As a result, many individuals, especially those with low income, struggle to secure adequate legal representation [Rhode 2004]. Foundation models have the potential to improve access to justice by reducing the cost, improving the quality, and extending the reach of legal services. In Figure 13, we describe the process by which a civil lawsuit is filed in a U.S. court and where foundation models may play a role in aiding both attorneys and judges.

Even before an attorney is involved in the legal process, clients may benefit from the deployment of foundation models. Recent work has used machine learning models to identify the relevant legal issues contained in a plain-language description of facts presented by a client. Tools like these can help provide a recommendation for the type of legal action needed to address the issue at hand or to recommend a specialized attorney. A number of other similar efforts have sought to increase

33https://spot.suffolklitlab.org/

[p. 61]

access to justice by providing information tailored to a client’s particular needs [Cabral et al. 2012; Brescia et al. 2014; Queudot et al. 2020; Westermann et al. 2019].

Once a client speaks with an attorney, prior to civil litigation, the attorney may seek to avoid a costly trial. At this stage, they can rely on foundation models to evaluate contracts, review terms of service, find relevant patents, and conduct other pre-litigation processes in order to ensure that their clients are at an advantage [Betts and Jaep 2017; Elwany et al. 2019; Lippi et al. 2019; Lee and Hsiang 2019; Hendrycks et al. 2021c; Hegel et al. 2021]. Notably, recent work has both described the challenges and benefits of using foundation models for contract review [Leivaditi et al. 2020; Hegel et al. 2021; Hendrycks et al. 2021c]. In addition to reviewing and drafting legal documents, client interactions and documents can be translated to reduce costs and barriers to the provision of legal services [Cuéllar 2019]. But translation of legal documents requires precision and an understanding of highly technical language, which makes collecting training data costly. Additionally, translating client statements or trial proceedings often requires an understanding of local dialects and language. This, too, makes it difficult to collect enough ground truth translation data to train on. As a result, traditional supervised methods rarely achieve the level of accuracy required in the legal domain [Vieira et al. 2020]. Foundation models may improve performance in this area over fully supervised mechanisms by adapting quickly in these low-resource contexts.

## Links

- Continues in: [3.2.1 Opportunities in law. (part 2)](/papers/foundation-models/3-2-1-opportunities-in-law-part-2.md)
- Parent section: [3.2 Law](/papers/foundation-models/3-2-law-part-1.md)
- Previous section: [3.2 Law](/papers/foundation-models/3-2-law-part-2.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
