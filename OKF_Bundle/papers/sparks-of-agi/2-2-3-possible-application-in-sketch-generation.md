---
type: Paper Section
title: "2.2.3 Possible application in sketch generation"
description: "Sparks of AGI, 2 Multimodal and interdisciplinary composition › 2.2 Vision › 2.2.3 Possible application in sketch generation, pp. 18–19."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["2 Multimodal and interdisciplinary composition", "2.2 Vision", "2.2.3 Possible application in sketch generation"]
pages: [18, 19]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=18"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 18–19"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 2.2.3 Possible application in sketch generation

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 2 Multimodal and interdisciplinary composition › 2.2 Vision › 2.2.3 Possible application in sketch generation · pp. 18–19*

[p. 18]

Text-to-image synthesis models have been widely explored in recent years, but they often suffer from a lack of spatial understanding capabilities and the inability to follow complex instructions [GPN+22]. For example, given a prompt such as “draw a blue circle on the left and a red triangle on the right”, these models may produce images that are visually appealing but do not match the desired layout or colors. On the other hand, GPT-4 can generate code from a prompt, which can be rendered as an image, in a way that is true to the instructions to a higher degree of accuracy. However, the quality of the rendered image is usually very low. Here, we explore the possibility of combining GPT-4 and existing image synthesis models by using the GPT-4 output as the sketch. As shown in Figure 2.8, this approach can produce images that have better quality and follow the instructions more closely than either model alone. We believe that this is a promising direction for leveraging the strengths of both GPT-4 and existing image synthesis models. It can also be viewed as a first example of giving GPT-4 access to tools, a topic we explore in much more depth in Section 5.1.

[p. 19]

GPT-4 and Stable Diffusion
Prompt: A screenshot of a city-building game in 3D. The screenshot is showing a terrain
where there is a river from left to right, there is a desert with a pyramid below the river, and
a city with many highrises above the river. The bottom of the screen has 4 buttons with the
color green, blue, brown, and red respectively.
GPT-4:        Stable Diffusion v2.1:     Stable Diffusion v2.1
with GPT-4’s sketch:

Figure 2.8: Combining GPT-4 and stable diffusion

## Links

- Parent section: [2.2 Vision](/papers/sparks-of-agi/2-2-vision.md)
- Previous section: [2.2.2 Image generation following detailed instructions (\`a la Dall-E)](/papers/sparks-of-agi/2-2-2-image-generation-following-detailed-instructions.md)
- Next section: [2.3 Music](/papers/sparks-of-agi/2-3-music.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)
