---
type: Paper Section
title: "4.6 Data"
description: "Foundation Models report, 4 TECHNOLOGY › 4.6 Data, p. 101."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.6 Data"]
pages: [101, 101]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=101"
    title: "On the Opportunities and Risks of Foundation Models, p. 101"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.6 Data

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.6 Data · p. 101*

[p. 101]

Authors: Laurel Orr, Simran Arora, Karan Goel, Avanika Narayan, Michael Zhang, Christopher Ré

Foundation models signal a paradigm shift where increasingly massive quantities of data are being “fed” to these models for improved adaptation performance [Devlin et al. 2019; Radford et al. 2021; Tolstikhin et al. 2021] with the overarching rule-of-thumb being "the more data the better" [Kaplan et al. 2020]. As previous sections have mentioned, this focus on data curation has raised concerns around the foundation model data lifecycle including (1) managing the data at such a large scale (§1: introduction), (2) integrating data across new modalities (§2.3: robotics, §3.1: healthcare), (3) reasoning over licensing and governance regulations — especially when considering the massing web-crawls used in foundation models training — (§3.1: healthcare, §5.4: legality), and (4) understanding the data quality (§4.4: evaluation).

While foundation models add new and difficult facets to these challenges, we see parallels between these issues and core challenges in communities such as data management and data analytics as well as industrial ML pipelines. For example, data management has long studied scalable declarative systems for data analysis, versioning, provenance, and integration—addressing challenges (1) and (2) [Zaharia et al. 2012; Cudré-Mauroux et al. 2009; Stonebraker and Weisberg 2013; Stonebraker and Ilyas 2018; Hellerstein and Stonebraker 2005]. Industry has pipelines dealing with challenge (3) to manage diverse data licenses and help mitigate data violations. There is an entire ecosystem of research and systems tackling challenge (4) to support interactive data analytics and visualization [Hohman et al. 2020]. While these solutions are not necessarily "foundation model-ready", we believe a path to better management of the foundation model data lifecycle should take inspiration from these existing systems.

In this section, we address managing the foundation model data lifecycle. We first outline four desiderata including data management at scale, support for heterogenous data sources, data governance, and data quality monitoring. We then envision how all of these requirements can be integrated into a holistic data management solution called a data hub. The data hub is simply a data management toolkit that can be used by the private or public sectors to better support the interactive management of the foundation model data lifecycle.

## Links

- Topic: [Self-supervised pre-training](/topics/self-supervised-pretraining.md)
- Parent section: [4 TECHNOLOGY](/papers/foundation-models/4-technology.md)
- Subsection: [4.6.1 Data Management Desiderata.](/papers/foundation-models/4-6-1-data-management-desiderata-part-1.md)
- Subsection: [4.6.2 Data Hub Solution.](/papers/foundation-models/4-6-2-data-hub-solution-part-1.md)
- Previous section: [4.5.4 Productionization of foundation models.](/papers/foundation-models/4-5-4-productionization-of-foundation-models.md)
- Next section: [4.6.1 Data Management Desiderata.](/papers/foundation-models/4-6-1-data-management-desiderata-part-1.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
