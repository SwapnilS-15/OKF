---
type: Paper Section
title: "5.2.1 Foundation models will be misused for harmful purposes. (part 2 of 3)"
description: "Foundation Models report, 5 SOCIETY › 5.2 Misuse › 5.2.1 Foundation models will be misused for harmful purposes. (part 2 of 3), pp. 137–138."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["5 SOCIETY", "5.2 Misuse", "5.2.1 Foundation models will be misused for harmful purposes."]
pages: [137, 138]
part: [2, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=137"
    title: "On the Opportunities and Risks of Foundation Models, pp. 137–138"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.2.1 Foundation models will be misused for harmful purposes. (part 2 of 3)

*On the Opportunities and Risks of Foundation Models › 5 SOCIETY › 5.2 Misuse › 5.2.1 Foundation models will be misused for harmful purposes. · pp. 137–138*

[p. 137]

96 [https://www.wsj.com/articles/fraudsters-use-ai-to-mimic-ceos-voice-in-unusual-cybercrime-case-11567157402](https://www.wsj.com/articles/fraudsters-use-ai-to-mimic-ceos-voice-in-unusual-cybercrime-case-11567157402)

97 [https://www.nytimes.com/2020/09/02/technology/peacedata-writer-russian-misinformation.html](https://www.nytimes.com/2020/09/02/technology/peacedata-writer-russian-misinformation.html)

98https://www.dw.com/en/social-media-uptick-in-honor-crime-in-middle-east/a-56370773

[p. 138]

5.2.2 Foundation models will be powerful detectors of harmful content.

While the generative capabilities of foundation models will provide ample misuse opportunities, these same abilities may make them strong detectors of harmful content. While these capabilities are equally relevant for detecting human- and model-generated content, we focus on the detection of model-generated content in this section. First, we outline the challenges that current manual detection approaches will face in discovering harmful misuses of foundation model. Then, we propose how the interactive and multimodal representation capabilities of foundation models may make them powerful tools for automatic detection of harmful content. Finally, we discuss the risks associated with deploying automatic detection models in online settings to combat potential foundation model misuse.

**Rethinking human interventions.** Currently, malicious practices are frequently uncovered (and on social media, sometimes removed) by humans searching the internet to uncover content origination. For example, fake social media profiles commonly steal profile photos from dating sites, which are discoverable through reverse image searches. Similarly, disinformation websites frequently use plagiarized content to mask deceptive content [DiResta and Grossman 2019], which is easily identified by conducting internet phrase searches. Foundation models will limit the efficacy of these detection strategies. Already, relatively unsophisticated disinformation campaigns have leveraged AI-generated photos to remove the possibility of discovery through reverse image search. Tools for assessing whether these photos are AI-generated are available, but foundation models will complicate this work — for text and video as well — challenging manual human discovery techniques [Ippolito et al. 2020; Clark et al. 2021].

**Foundation models as detectors.** The same abilities of foundation models that make them strong generators of creative content may make them strong detectors of model-generated content. Existing works demonstrate that foundation models can be adapted to detect disinformation from text generators [Zellers et al. 2019b] — which generate statistical textual artifacts [Holtzman et al. 2020] — and that they can be used to evaluate the toxicity levels of their own generations using prompt questions [Schick et al. 2021]. Below, we describe how future foundation models will enable more powerful detection systems of machine-generated, harmful content.

Improvements in the interactive and multimodal interfaces of foundation models will provide new opportunities to improve detection of foundation model misuse for harmful content generation. Current statistical detectors must be retrained and re-deployed to integrate new knowledge about the textual content of misuse strategies [Dinan et al. 2019]. The rapid learning capabilities of foundation models (§4.3: adaptation) may allow them to adapt from human feedback to new misuse strategies that the foundation model was not initially trained to recognize [Lee et al. 2021a].

Simultaneously, the multimodal abilities of foundation models will enable more expressive representation of misuse ecosystems. Prior work has explored how misinformation spreads more rapidly across social networks than authentic content [Starbird et al. 2018; Vosoughi et al. 2018], yielding recognizable signatures when analyzed retrospectively. The multimodal capabilities of foundation models could allow them to jointly learn representations of harmful content and its typical dissemination signature on social networks. These joint representations could provide powerful tools for predicting whether certain types of automatically-generated content are indicative of misuse behavior.

99 [https://www.theatlantic.com/ideas/archive/2020/09/future-propaganda-will-be-computer-generated/616400/](https://www.theatlantic.com/ideas/archive/2020/09/future-propaganda-will-be-computer-generated/616400/)

100For a Middle East campaign example, see [https://www.thedailybeast.com/right-wing-media-outlets-duped-by-a-middle-east-propaganda-campaign.](https://www.thedailybeast.com/right-wing-media-outlets-duped-by-a-middle-east-propaganda-campaign)For an example from Cuba, see [https://raw.githubusercontent.com/stanfordio/publications/main/twitter-CU-202009.pdf](https://raw.githubusercontent.com/stanfordio/publications/main/twitter-CU-202009.pdf)

## Links

- Topic: [Misuse and disinformation](/topics/misuse-and-disinformation.md)
- Previous part: [5.2.1 Foundation models will be misused for harmful purposes. (part 1)](/papers/foundation-models/5-2-1-foundation-models-will-be-misused-for-harmful-pur-part-1.md)
- Continues in: [5.2.1 Foundation models will be misused for harmful purposes. (part 3)](/papers/foundation-models/5-2-1-foundation-models-will-be-misused-for-harmful-pur-part-3.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
