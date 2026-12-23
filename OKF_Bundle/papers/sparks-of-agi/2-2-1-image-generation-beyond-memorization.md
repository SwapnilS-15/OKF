---
type: Paper Section
title: "2.2.1 Image generation beyond memorization"
description: "Sparks of AGI, 2 Multimodal and interdisciplinary composition › 2.2 Vision › 2.2.1 Image generation beyond memorization, pp. 16–17."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["2 Multimodal and interdisciplinary composition", "2.2 Vision", "2.2.1 Image generation beyond memorization"]
pages: [16, 17]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=16"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 16–17"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 2.2.1 Image generation beyond memorization

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 2 Multimodal and interdisciplinary composition › 2.2 Vision › 2.2.1 Image generation beyond memorization · pp. 16–17*

[p. 16]

One may hypothesize, however, that the model simply copied the code from training data, where similar images appear. Given that this version of the model is non-multimodal, one may further argue that there is no reason to expect that it would understand visual concepts, let alone that it would be able to create, parse and manipulate images. Yet, the model appears to have a genuine ability for visual tasks, rather than just copying code from similar examples in the training data. The evidence below strongly supports this claim, and demonstrates that the model can handle visual concepts, despite its text-only training.

In the first example we prompted the model to draw a person by combining the shapes of the letters Y, O and H (see Figure 2.5 for the exact prompt and the result).

GPT-4
Produce TikZ code that draws a person composed from letters in the
alphabet. The arms and torso can be the letter Y, the face can be the
letter O (add some facial features) and the legs can be the legs of the
letter H. Feel free to add other features.
The torso is a bit too long, the arms are too short and it looks like the
right arm is carrying the face instead of the face being right above the
torso. Could you correct this please?
Please add a shirt and pants.

Figure 2.5: A stick figure composed of alphabet symbols

[p. 17]

GPT-4
You will be given a name of an object (such as Car, Chair, Elephant) and a letter in the alphabet. Your
goal is to first produce a 1-line description of how that object can be combined with the letter in an
image (for example, for an elephant and the letter J, the trunk of the elephant can have a J shape, and
for the letter A and a house, the house can have an A shape with the upper triangle of the A being the
roof). Following the short description, please create SVG code to produce this (in the SVG use shapes
like ellipses, triangles etc and polygons but try to defer from using quadratic curves).
Round 1: A pig and the letter H.
Description: The pig can be lying on its back with its four legs forming the two
vertical bars of the H, and its curly tail forming the horizontal bar.
Round 2: A house and the letter U.
Description: A house with a U shape, where the two vertical lines of the U are the
walls and the horizontal line is the floor. The roof is a triangle above the U.
Round 3: A chair and the letter K.
Description: The back of the chair can have a K shape, with two vertical lines and
a diagonal line connecting them. The seat of the chair can be a rectangle.
Round 4: A dog and the letter Q.
Description: The dog is sitting with its tail curled around its body, forming a Q
shape. The Q is filled with orange and has a black outline.
Round 5: A car and the letter E.
Description: The car has an E shape on its front bumper, with the horizontal lines
of the E being lights and the vertical line being the license plate.

Figure 2.6: Images combining alphabet letters and objects.

The letters of O, H and Y are created using draw-line and draw-circle commands and the model manages to position them in a way that results in a reasonably-looking stick figure. It is plausible that the training data contains information about the geometric shapes of different letters, and perhaps the fact that the letter Y could look like a torso with arms pointing upwards can also be inferred from the training data. Arguably, it is much less obvious that the model would be able to infer from the training data what is a reasonable way to position those letters in order to draw a reasonably-looking stick figure. In a second iteration, we prompted the model to correct the proportions of the torso and arms, and place the head in the center. Finally, we asked the model to add a shirt and pants (see Figure 2.5 for the exact prompt and the result). To further probe the model’s grasp of geometric concepts, we also asked it to create images that blend objects with letters of the alphabet. The model had to first invent a reasonable way of merging the object and the letter, and then produce the image. The results, shown in Figure 2.6, demonstrate that GPT-4 can usually preserve the identity of both the object and the letter and combine them in a creative way.

## Links

- Topic: [Multimodality](/topics/multimodality.md)
- Parent section: [2.2 Vision](/papers/sparks-of-agi/2-2-vision.md)
- Previous section: [2.2 Vision](/papers/sparks-of-agi/2-2-vision.md)
- Next section: [2.2.2 Image generation following detailed instructions (\`a la Dall-E)](/papers/sparks-of-agi/2-2-2-image-generation-following-detailed-instructions.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)
