---
type: Paper Section
title: "2.2 Vision (part 1 of 2)"
description: "Foundation Models report, 2 CAPABILITIES › 2.2 Vision (part 1 of 2), pp. 28–29."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["2 CAPABILITIES", "2.2 Vision"]
pages: [28, 29]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=28"
    title: "On the Opportunities and Risks of Foundation Models, pp. 28–29"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 2.2 Vision (part 1 of 2)

*On the Opportunities and Risks of Foundation Models › 2 CAPABILITIES › 2.2 Vision · pp. 28–29*

[p. 28]

Authors: Shyamal Buch, Drew A. Hudson, Frieda Rong, Alex Tamkin, Xikun Zhang, Bohan Wu, Ehsan Adeli, Stefano Ermon, Ranjay Krishna, Juan Carlos Niebles, Jiajun Wu, Li Fei-Fei

Fig. 7. By harnessing self-supervision at scale, foundation models for vision have the potential to distill raw, multimodal sensory information into visual knowledge, which may effectively support traditional perception tasks and possibly enable new progress on challenging higher-order skills like temporal and commonsense reasoning (§2.2.1: vision-capabilities). These inputs can come from a diverse range of data sources and application domains, suggesting promise for applications in healthcare and embodied, interactive perception settings (§2.2.2: vision-challenges). Image credits [Zamir et al. 2018; Haque et al. 2020].

Vision underlies one of the primary modes through which a living organism understands its environment. The ability to see enables the near-constant, long-range gathering of dense signals, a critical capability developed over an evolutionary time-scale in a diverse range of life forms [Parker 2003; Zhang and Shu 2021]. For a skill executed effortlessly by even simple living creatures, transferring the same abilities to machines has proved remarkably challenging, leading computer vision and robotics researcher Hans Moravec in 1988 to observe a paradox: in AI, (what were considered) hard problems are easy and likewise easy problems are hard, and among the “easiest” problems of them all is the visual acuity which we use each day to continually interpret complex scenes in a matter of milliseconds [Moravec 1988; Thorpe et al. 1996; Fei-Fei et al. 2007].

On the other end of this formidable challenge is the substantial scope of transformative applications which computer vision holds the key to: self-driving cars that can free commuters from gridlock (§2.3: robotics), life-saving AI tools that can assist overworked specialists by detecting rare medical events (§3.1: healthcare), next-generation tools for multimedia creation and editing (§2.5: interaction), among others. Reflecting on the applications and settings where human perception is instrumental offers a sense of the potential areas where computer vision can assist and transform.

[p. 29]

The field of computer vision and the challenges we define draw inspiration in many ways from human perception capabilities. Several classical theories [e.g., Biederman 1972; McClelland and Rumelhart 1981; Marr 1982] suggested that humans may perceive real world scenes by contextualizing parts as a larger whole, and pointed the way for computer vision techniques to progressively model the physical world with growing levels of abstractions [Lowe 1992; Girshick et al. 2014]. Gibson [1979] suggested that human vision is inherently embodied and interactive ecological environments may play a key role in its development. These ideas continue to motivate the ongoing development of computer vision systems, iterating towards a contextual, interactive, and embodied perception of the world.

In the context of computer vision, foundation models translate raw perceptual information from diverse sources and sensors into visual knowledge that may be adapted to a multitude of downstream settings (Figure 7). To a large extent, this effort is a natural evolution of the key ideas that have emerged from the field over the last decade. The introduction of ImageNet [Deng et al. 2009] and the advent of supervised pretraining led to a deep learning paradigm shift in computer vision. This transition marked a new era, where we moved beyond the classic approaches and task-specific feature engineering of earlier days [Lowe 2004; Bay et al. 2006; Rosten and Drummond 2006] towards models that could be trained once over large amounts of data, and then adapted for a broad variety of tasks, such as image recognition, object detection, and image segmentation [Krizhevsky et al. 2012; Szegedy et al. 2015; He et al. 2016a; Simonyan and Zisserman 2015]. This idea remains at the core of foundation models.

## Links

- Topic: [Multimodality](/topics/multimodality.md)
- Continues in: [2.2 Vision (part 2)](/papers/foundation-models/2-2-vision-part-2.md)
- Parent section: [2 CAPABILITIES](/papers/foundation-models/2-capabilities.md)
- Subsection: [2.2.1 Key capabilities and approaches.](/papers/foundation-models/2-2-1-key-capabilities-and-approaches-part-1.md)
- Subsection: [2.2.2 Central research challenges.](/papers/foundation-models/2-2-2-central-research-challenges-part-1.md)
- Previous section: [2.1.4 Inspiration from human language acquisition.](/papers/foundation-models/2-1-4-inspiration-from-human-language-acquisition-part-2.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
