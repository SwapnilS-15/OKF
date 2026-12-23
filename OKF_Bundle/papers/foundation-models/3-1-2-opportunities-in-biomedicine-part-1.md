---
type: Paper Section
title: "3.1.2 Opportunities in biomedicine. (part 1 of 2)"
description: "Foundation Models report, 3 APPLICATIONS › 3.1 Healthcare and biomedicine › 3.1.2 Opportunities in biomedicine. (part 1 of 2), pp. 56–57."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["3 APPLICATIONS", "3.1 Healthcare and biomedicine", "3.1.2 Opportunities in biomedicine."]
pages: [56, 57]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=56"
    title: "On the Opportunities and Risks of Foundation Models, pp. 56–57"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 3.1.2 Opportunities in biomedicine. (part 1 of 2)

*On the Opportunities and Risks of Foundation Models › 3 APPLICATIONS › 3.1 Healthcare and biomedicine › 3.1.2 Opportunities in biomedicine. · pp. 56–57*

[p. 56]

Foundation models may facilitate biomedical research such as discovery of drugs and understanding of diseases, which ultimately translates to improved healthcare solutions [Hanney et al. 2015]. Currently, biomedical discovery requires significant human resources, experimental time and financial costs. For instance, drug development involves a complex process, from basic drug research of protein target identification and potent molecule discovery to clinical development (e.g., clinical trials) to the final drug approval, which typically takes over 10 years and costs more than one billion dollars [Wouters et al. 2020]. Facilitating and accelerating biomedical discovery using existing data and published findings is an imperative problem in biomedicine [Yu et al. 2018]. In particular, a novel disease outbreak such as COVID-19 costs millions of lives and trillions of dollars [Lalmuanawma et al. 2020; McKibbin et al. 2020]; if we can speed up drug development for new diseases, that would be very helpful. Foundation models can be particularly helpful for biomedical discovery in two aspects. First, foundation models have a strong generative capability (e.g., coherent text generation in GPT-3), which can help generative tasks in biomedical research such as generating experimental protocols (clinical trials) and designing molecules that work (drug discovery) given existing data [Kadurin et al. 2017; Harrer et al. 2019]. Second, foundation models have a potential to integrate diverse data modalities in medicine, which enables investigating biomedical concepts (e.g., disease) from multiple scales (using molecule-, patient- and population-level data) and multiple knowledge sources (using imaging, textual and chemical descriptions). This facilitates biomedical discoveries that are difficult to obtain if using single-modality data [Lanckriet et al. 2004; Aerts et al. 2006; Kong et al. 2011; Ribeiro et al. 2012; Wang et al. 2014, 2015c; Ruiz et al. 2020; Wu et al. 2021h]. Foundation models also enable transfer knowledge across modalities. Lu et al. [2021a] showed how a transformer model trained on natural language (a data-rich modality) could be adapted for other sequence-based tasks such as protein fold prediction, which is a long-studied predictive task in biomedicine [Jumper et al. 2020]. Below are examples of important tasks in biomedicine that will benefit from foundation models.

**Drug discovery.** To discover a drug or a therapeutic that treats a disease, researchers must first identify a target (e.g., proteins, genes, RNA causally implicated in the disease) and must then search for molecules (e.g., chemical compounds, antibodies) that bind to the target and treat the disease. Typically, identifying the appropriate target and generating a corresponding molecule requires years of expensive wet lab experiments [Hughes et al. 2011; Schenone et al. 2013; Schneider 2018]. Foundation models’ generativity can improve the search space and efficiency (see §2.4: reasoning), which not only reduces the amount of experiments but also helps to discover new and better drugs [Jin et al. 2018; You et al. 2018; Walters and Barzilay 2020; Stokes et al. 2020]. Moreover, the simultaneous solution of related drug discovery problems (i.e., target identification, efficacy prediction, side effect prediction, and others) by a single foundation model may improve the solutions to each of them [Ramsundar et al. 2015; Camacho et al. 2018; Duran-Frigola et al. 2020; Huang et al. 2021a]. As an example, one area where foundation models have shown significant potential for impacting therapeutic design is the modeling of proteins using language models. Successful applications range from predicting viral mutations that can escape a vaccine-induced immune response to predicting protein docking potential for better design of therapeutic antibodies [Bepler and Berger 2021; Hie et al. 2021; Tsaban et al. 2021; Wu et al. 2021b; Rives et al. 2021].

**Personalized medicine.** Personalized medicine aims to select the optimal treatment for individual patients based on their health history, genetics, imaging, and other personal measurements [Collins

[p. 57]

and Varmus 2015; Ashley 2016]. For instance, given a set of drugs and a patient genome, foundation models may help predict which drug is likeliest to treat the patient with minimal side effects [Whirl-Carrillo et al. 2012; Tatonetti et al. 2012; Gerstung et al. 2017; Grinfeld et al. 2018; Adam et al. 2020]. Foundation models are uniquely powerful in their ability to integrate multimodal patient data ranging from the EHR [Rajkomar et al. 2018] to medical imaging [Bera et al. 2019; Ouyang et al. 2020] to drug and molecular measurements [Gottlieb et al. 2011; Ruiz et al. 2020] to make an optimal prediction.

## Links

- Continues in: [3.1.2 Opportunities in biomedicine. (part 2)](/papers/foundation-models/3-1-2-opportunities-in-biomedicine-part-2.md)
- Parent section: [3.1 Healthcare and biomedicine](/papers/foundation-models/3-1-healthcare-and-biomedicine.md)
- Previous section: [3.1.1 Opportunities in healthcare.](/papers/foundation-models/3-1-1-opportunities-in-healthcare.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
