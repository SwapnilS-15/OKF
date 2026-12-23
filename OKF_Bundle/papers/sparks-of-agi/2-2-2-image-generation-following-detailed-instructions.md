---
type: Paper Section
title: "2.2.2 Image generation following detailed instructions (\\`a la Dall-E)"
description: "Sparks of AGI, 2 Multimodal and interdisciplinary composition › 2.2 Vision › 2.2.2 Image generation following detailed instructions (\\`a la Dall-E), pp. 17–18."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["2 Multimodal and interdisciplinary composition", "2.2 Vision", "2.2.2 Image generation following detailed instructions (\\`a la Dall-E)"]
pages: [17, 18]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=17"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 17–18"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 2.2.2 Image generation following detailed instructions (\`a la Dall-E)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 2 Multimodal and interdisciplinary composition › 2.2 Vision › 2.2.2 Image generation following detailed instructions (\`a la Dall-E) · pp. 17–18*

[p. 17]

To further test GPT-4’s ability to generate and manipulate images, we tested the extent to which it can follow detailed instructions on creating and editing figures. This task requires not only generative skills, but also interpretive, compositional, and spatial skills.

[p. 18]

The first example instructs the model to generate a 2D image with the description “A frog hops into a bank and asks the teller, ‘Do you have any free lily pads?’ The teller responds, ‘No, but we do offer low interest loans for pond upgrades.’ ”. We made several attempts to generate the image, each time, the generation matches the description with the key objects frog, teller, bank, and the two texts. We picked the most visually appealing version. Inspired by the standard image generation workflow, we then ask GPT-4 to upscale the figure by adding more details. GPT-4 adds a bank sign, some windows, a car, a traffic light, a few clouds, and makes the frog hold a flower. Finally, we ask GPT-4 to perform various tasks, such as adding a few objects relative to the existing objects, recoloring some objects and changing the z-order of some objects. GPT-4 does all tasks correctly. The final result is shown in Figure 2.7 (a) and the prompt in Figure B.4.

Our second example is an attempt to generate a 3D model using Javascript. We instruct GPT-4 with the prompt “A fantasy landscape of floating islands, waterfalls, and bridges, with a dragon flying in the sky and a castle on the largest island.” Similar to the 2D experiment, we ask GPT-4 to modify the 3D model in various ways, such as adding, relocating, recoloring objects and changing the trajectory of the dragon. Again, GPT-4 does many of the tasks correctly. The final result is shown in Figure 2.7 (b) and the prompt in Figure B.5. It is a 3D animation with multiple dragons is circling above the islands.

Figure 2.7: Examples of 2D, 3D images generated according to instructions.

## Links

- Parent section: [2.2 Vision](/papers/sparks-of-agi/2-2-vision.md)
- Previous section: [2.2.1 Image generation beyond memorization](/papers/sparks-of-agi/2-2-1-image-generation-beyond-memorization.md)
- Next section: [2.2.3 Possible application in sketch generation](/papers/sparks-of-agi/2-2-3-possible-application-in-sketch-generation.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)
