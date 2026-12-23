---
type: Paper Section
title: "2.2.2 Central research challenges. (part 2 of 3)"
description: "Foundation Models report, 2 CAPABILITIES › 2.2 Vision › 2.2.2 Central research challenges. (part 2 of 3), pp. 32–33."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["2 CAPABILITIES", "2.2 Vision", "2.2.2 Central research challenges."]
pages: [32, 33]
part: [2, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=32"
    title: "On the Opportunities and Risks of Foundation Models, pp. 32–33"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 2.2.2 Central research challenges. (part 2 of 3)

*On the Opportunities and Risks of Foundation Models › 2 CAPABILITIES › 2.2 Vision › 2.2.2 Central research challenges. · pp. 32–33*

[p. 32]

**Computational efficiency and dynamics modeling.** Humans are surprisingly efficient at processing the continuous visual stream of objects, scenes, and events necessary to support an understanding of event dynamics [Zacks et al. 2001; Tversky and Zacks 2013]. Foundation models in language (§2.1: language) have shown initial steps towards modeling longer-term coherence of events; the analogous ability to capture long-range temporal correlations and causal coherence in visual input would stand to benefit downstream settings like robotics [Dai et al. 2019; Alyamkin et al. 2019; Goel et al. 2020b; Feng et al. 2019, §2.3: robotics]. However, relative to word token-level inputs in language, low-level computer vision inputs are extremely high-dimensional: a single 1080p frame contains over 2 million pixels. In this context, modeling the richer event dynamics in long-range video sequences seems like a daunting endeavor, especially with additional modalities (e.g., speech, optical flow, etc.) and increasing resolutions. Understandably, a naïve approach to fully processing every individual pixel is likely prohibitive. Current vision models [e.g., Radford et al. 2021; Sun et al. 2019a; Tan and Bansal 2019; Kim et al. 2021a] often address this by processing embeddings that summarize image patches or even groups of frames altogether, but this has the potential drawback of losing fine-grained details [Ramesh et al. 2021]. In addition to considerations of the raw input space, foundation models for vision may need to revisit the design of fundamental architecture primitives (§4.1: modeling) for efficient and effective modeling: alternatives to 3D convolutions may better address its cubic complexity [Fan et al. 2020; Sitzmann et al. 2019], while particle-based representations may prove more effective for modeling physical dynamics [Bear et al. 2021]. Further, deployment of these vision models to downstream application settings will also necessitate advancements in systems design (§4.5: systems). Taken together, the bottleneck of efficient and effective modeling for larger-scale, dynamic vision inputs remains a multi-faceted research direction that must be addressed going forward.

**Training, environments, and evaluation.** Equally critical to realizing the potential of foundation models are the supporting elements for training and evaluating them. Current foundation models for vision have largely focused on a small subset of modalities shown in Figure 7 (e.g., datasets of RGB images and text), since these are perhaps the most readily accessible [Changpinyo et al. 2021; Radford et al. 2021]. This motivates the development and use of additional large-scale training datasets which contain a diverse collection of inputs across a broad spectrum of modalities. While additional annotations may not strictly be necessary, the input quality impacts the learning efficiency of the models; techniques that leverage foundation models of other types (e.g., language) to help improve quality are a promising route forward [Zellers et al. 2021b]. We also want to consider settings beyond static datasets: classic studies have suggested that perceptual understanding in humans is linked to its embodiment and interactive, ecological settings [Gibson 1979]. As stepping stones towards longer-term capabilities of embodiment and interaction (§2.3: robotics), ongoing development of simulation environments that capture physical, visual, and ecological realism with multiple modalities and viewpoints may play an important role in providing scalable and high-fidelity visual inputs for this goal [Kolve et al. 2017a; Savva et al. 2019b; Gan et al. 2020; Shen et al. 2021a; Srivastava et al. 2021]. Finally, there is the question of metrics: how do we evaluate the faithfulness of generative foundation model outputs with respect to semantics? Standard metrics like Fréchet Inception Distance, suffer from known flaws [Bińkowski et al. 2018]; such issues

[p. 33]

parallel ones in natural language processing (e.g., metrics like BLEU do not correlate with causal judgements from humans). Having human judgements as part of evaluation may be one route, but incurs significant cost and may not be as scalable [Zhou et al. 2019; Khashabi et al. 2021]. The outstanding and open challenges surrounding the training (§4.2: training), data (§4.6: data), and evaluation (§4.4: evaluation) settings for vision foundation models are indeed quite nuanced, and will be a central area of research going forward.

## Links

- Previous part: [2.2.2 Central research challenges. (part 1)](/papers/foundation-models/2-2-2-central-research-challenges-part-1.md)
- Continues in: [2.2.2 Central research challenges. (part 3)](/papers/foundation-models/2-2-2-central-research-challenges-part-3.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
