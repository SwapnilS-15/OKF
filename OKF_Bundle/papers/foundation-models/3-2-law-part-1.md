---
type: Paper Section
title: "3.2 Law (part 1 of 2)"
description: "Foundation Models report, 3 APPLICATIONS › 3.2 Law (part 1 of 2), pp. 59–60."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["3 APPLICATIONS", "3.2 Law"]
pages: [59, 60]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=59"
    title: "On the Opportunities and Risks of Foundation Models, pp. 59–60"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 3.2 Law (part 1 of 2)

*On the Opportunities and Risks of Foundation Models › 3 APPLICATIONS › 3.2 Law · pp. 59–60*

[p. 59]

Authors: Peter Henderson, Lucia Zheng, Jenny Hong, Neel Guha, Mark Krass, Julian Nyarko, Daniel E.

Ho

Fig. 13. An example of various steps of a civil case in the United States and where foundation models might help. At each stage different modalities might need to be processed and adaptation is needed to a new court or legal perspective.

From family court to criminal justice and from environmental policy to corporate transactions, the reach of the law is vast. In the United States, there are over 1.3M lawyers [American Bar Association 2021] and annual revenues for legal services exceed \$300B [MarketLine 2021]. Yet “access to justice” remains far out of reach for most. Legal services can be prohibitively expensive. Roughly 86% of low-income individuals with civil legal problems in the United States, for instance, report receiving inadequate or no legal help [Legal Services Corporation 2017]. Even when counsel is appointed, lawyers might be strained by increasingly large caseloads. Studies have shown that public defenders, for example, are often overworked and underfunded [Lefstein and Spagenberg 2009; Schumm 2012; American Bar Association 2004]. The U.S. Department of Justice reported that in 2007, 73% of county-based public defender offices exceeded the maximum recommended limit of cases received per attorney and 15 of 19 reporting state public defender programs exceeded the maximum recommended limit of felony or misdemeanor cases per attorney [Farole and Langston 2010; Langston and Farole 2010]. Even in a country with one of the highest per capita rates of attorneys, justice can appear out of reach. U.S. President Jimmy Carter once opined, “Ninety percent of our lawyers serve ten percent of our people. We are overlawyered and underrepresented” [Carter 1978]. According to a leading voice in access to justice, technology may provide a path forward [Rhode 2014], a view echoed by many others [Cabral et al. 2012].

What role might foundation models play in the law? A major promise is that foundation models can improve access to justice and government services by leveling procedural and financial barriers to legal services. The challenges posed by legal applications can, in turn, motivate basic research questions for foundation models. Many legal applications pose unique challenges to computational solutions. Legal language is specialized and legal outcomes often rely on the application of ambiguous and unclear standards to varied and previously unseen fact patterns. At the same time, due to its high costs, labeled training data is scarce. Depending on the specific task, these idiosyncrasies

31We restrict our discussion to legal applications in the United States because of the expertise of the authors. Some discussion here may apply to legal venues globally, however.

32We note that for the purposes of this section we consider foundation models to be any self-supervised pretrained model that is used to quickly adapt to new contexts with little supervised learning. See also the discussion in §1: introduction and §2.6: philosophy for an expanded definition.

[p. 60]

can pose insurmountable obstacles to the successful deployment of traditional models. In contrast, their flexibility and capability to learn from few examples suggest that foundation models could be uniquely positioned to address the aforementioned challenges.

Throughout this section, foundation models may take as context many modalities as evidence: audio during trial proceedings, video and images during discovery, and text in conducting legal research. Yet, the majority of legal tasks in which reliance on foundation models will be beneficial involve text-based inputs and outputs. As such, we mainly focus on text-based domains while only briefly discussing others. To ground the discussion, Figure 13 describes the stages of a civil lawsuit in the United States and where foundation models might come into play in this process. Figure 14 shows the logic flow required to generate just part of one paragraph of a legal brief, which might serve as a concrete example of a task that foundation models might one day be used for.

## Links

- Continues in: [3.2 Law (part 2)](/papers/foundation-models/3-2-law-part-2.md)
- Parent section: [3 APPLICATIONS](/papers/foundation-models/3-applications.md)
- Subsection: [3.2.1 Opportunities in law.](/papers/foundation-models/3-2-1-opportunities-in-law-part-1.md)
- Subsection: [3.2.2 How can foundation models uniquely help?](/papers/foundation-models/3-2-2-how-can-foundation-models-uniquely-help.md)
- Subsection: [3.2.3 What are foundation models lacking that requires more research?](/papers/foundation-models/3-2-3-what-are-foundation-models-lacking-that-requires-part-1.md)
- Previous section: [3.1.3 Challenges and future research in foundation models.](/papers/foundation-models/3-1-3-challenges-and-future-research-in-foundation-mode.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
