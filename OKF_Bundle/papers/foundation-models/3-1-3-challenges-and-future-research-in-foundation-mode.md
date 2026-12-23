---
type: Paper Section
title: "3.1.3 Challenges and future research in foundation models."
description: "Foundation Models report, 3 APPLICATIONS › 3.1 Healthcare and biomedicine › 3.1.3 Challenges and future research in foundation models., pp. 57–58."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["3 APPLICATIONS", "3.1 Healthcare and biomedicine", "3.1.3 Challenges and future research in foundation models."]
pages: [57, 58]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=57"
    title: "On the Opportunities and Risks of Foundation Models, pp. 57–58"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 3.1.3 Challenges and future research in foundation models.

*On the Opportunities and Risks of Foundation Models › 3 APPLICATIONS › 3.1 Healthcare and biomedicine › 3.1.3 Challenges and future research in foundation models. · pp. 57–58*

[p. 57]

While there are potential opportunities for foundation models to help, healthcare/biomedical applications also pose unique challenges that motivate further research in foundation models.

**Multimodality.** Medical data are highly multimodal, with various data types (text, image, video, database, molecule), scales (molecule, gene, cell, tissue, patient, population) [Kong et al. 2011; Ruiz et al. 2020], and styles (professional and lay language) [Lavertu and Altman 2019; Li et al. 2019]. Current self-supervised models are developed for each modality (e.g., text [Lee et al. 2020b], image [Chaitanya et al. 2020], gene [Ji et al. 2021], protein [Jumper et al. 2020]), and do not jointly learn from diverse modalities. To learn the inter-modality and cross-modality information from these diverse multimodal medical data, we need to investigate both feature-level and semantic-level fusion strategies in the training of foundation models. If done effectively, this has a potential to unify biomedical knowledge and facilitate discoveries as discussed in §3.1.2: biomed-tasks.

**Explainability.** Explainability — providing evidence and logical steps for decision making — is crucial in healthcare and biomedicine [Holzinger et al. 2019], and is made obligatory under the General Data Protection Regulation (GDPR). For instance, in diagnosis and clinical trials, patient symptoms and temporal relevance must be explained as evidence. This helps the resolution of potential disagreement between the system and human experts. Explainability is also needed for informed consent in healthcare [Amann et al. 2020]. However, current foundation models’ training objectives do not include explainability, requiring future research in this direction [Linardatos et al. 2021]. Incorporation of knowledge graphs may be a step to further improve model explainability [Roberts et al. 2020; Xu et al. 2020; Jin et al. 2021]. Readers are refered to §4.11: interpretability for more discussion on explainability.

**Legal and ethical regulations.** Healthcare applications must observe legal and ethical regulations with guarantees, such as patient safety, privacy and fairness. For instance, regarding safety, predictions made by foundation models must be factually accurate with established medical knowledge, and must quantify uncertainty or choose to defer to an expert when uncertain [Challen et al. 2019; Mozannar and Sontag 2020]. For privacy, the use of patient health records must observe the privacy laws, such as HIPAA [Act 1996] in the case of the US. Federated learning is one potential solution to keeping the raw, sensitive data private in the training of foundation models [Chamikara et al. 2021]. For fairness, researchers will need to be mindful of common pitfalls or otherwise risk exacerbating existing social inequalities [Chen et al. 2019; Wiens et al. 2019; Chen et al. 2020b]. They must

[p. 58]

ensure that the training and evaluation data for foundation models is sufficiently representative of different sexes, races, ethnicities and socioeconomic backgrounds; an area where medical datasets and clinical trials have had a long history of bias [Martinez-Martin et al. 2020; Kaushal et al. 2020]. Research is also needed to debias and regularize models to ensure fairness when representative data is scarce [Zhao et al. 2020a]. Foundation model developers also need to consult with ethics and law researchers, and observe regulations in the specific circumstances (e.g., country, region) where they are deployed. We also refer readers to §4.7: security, §4.8: robustness, §5.1: fairness, §5.4: legality for details on privacy, robustness, fairness and legality.

**Extrapolation.** The process of biomedical discovery involves extrapolation. For instance, foundation models must be able to quickly adapt to new experimental technologies (e.g., new assays, new imaging techniques such as high resolution microscopy) or new settings (e.g., new target diseases such as COVID-19) [Jaroch et al. 2018; Benam et al. 2019]. The ability to leverage existing datasets and extrapolate to new settings is a key machine learning challenge in biomedicine [Snell et al. 2017; Ma et al. 2021b]. While GPT-3 exhibits some extrapolation behaviors (e.g., generating new text not seen before), its mechanism is unclear and still in its infancy. Further research is needed for improving the extrapolation capability of foundation models, especially when considering the diverse range of data modalities and tasks that is inherent to healthcare and biomedicine but is not commonly studied in current GPT-3 and related models. Also see §4.8: robustness.

## Links

- Parent section: [3.1 Healthcare and biomedicine](/papers/foundation-models/3-1-healthcare-and-biomedicine.md)
- Previous section: [3.1.2 Opportunities in biomedicine.](/papers/foundation-models/3-1-2-opportunities-in-biomedicine-part-2.md)
- Next section: [3.2 Law](/papers/foundation-models/3-2-law-part-1.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
