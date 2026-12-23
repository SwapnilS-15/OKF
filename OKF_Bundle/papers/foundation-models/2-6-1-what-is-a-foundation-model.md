---
type: Paper Section
title: "2.6.1 What is a foundation model?"
description: "Foundation Models report, 2 CAPABILITIES › 2.6 Philosophy of understanding › 2.6.1 What is a foundation model?, pp. 48–49."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["2 CAPABILITIES", "2.6 Philosophy of understanding", "2.6.1 What is a foundation model?"]
pages: [48, 49]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=48"
    title: "On the Opportunities and Risks of Foundation Models, pp. 48–49"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 2.6.1 What is a foundation model?

*On the Opportunities and Risks of Foundation Models › 2 CAPABILITIES › 2.6 Philosophy of understanding › 2.6.1 What is a foundation model? · pp. 48–49*

[p. 48]

There is not a precise technical definition of foundation model. Rather, this is an informal label for a large family of models, and this family of models is likely to grow and change over time in response to new research. This poses challenges to reasoning about their fundamental properties. However, there is arguably one defining characteristic shared by all foundation models: they are self-supervised. Our focus is on the case where self-supervision is the model’s only formal objective.

In self-supervision, the model’s sole objective is to learn abstract co-occurrence patterns in the sequences of symbols it was trained on. This task enables many of these models to generate plausible strings of symbols as well. For example, many foundation models are structured so that one can prompt them with a sequence like “The sandwich contains peanut” and ask them to generate a continuation – say, “butter and jelly”. Other models are structured so that they are better at filling in gaps; you might prompt a model with “The sandwich contains \_\_ and jelly” and expect it to fill in “peanut butter”. Both capabilities derive from these models’ ability to extract co-occurrence patterns from their training data.

There is no obvious sense in which this kind of self-supervision tells the model anything about what the symbols mean. The only information it is given directly is information about which words tend to co-occur with which other words. On the face of it, knowing that “The sandwich contains peanut” is likely to be continued with “butter and jelly” says nothing about what sandwiches are, what jelly is, how these objects will be combined, etc. This might seem to suggest an inherent limitation on what a foundation model could achieve. However, we need not restrict the model to seeing only textual input. A foundation model might be trained on a wide range of different symbols: not just language but also computer code, database files, images, audio, and sensor readings. As long as it is just learning co-occurrence patterns of the sequences it is exposed to, then it counts as a foundation model by our definition. As part of this learning, the model might come to represent strong associations between a given piece of text and a particular sensor reading, or between a

[p. 49]

sequence of pixel values and a database entry. These associations might reflect important aspects of the world we inhabit and the language we use to talk about it.

## Links

- Topic: [Foundation model](/topics/foundation-model.md)
- Parent section: [2.6 Philosophy of understanding](/papers/foundation-models/2-6-philosophy-of-understanding.md)
- Previous section: [2.6 Philosophy of understanding](/papers/foundation-models/2-6-philosophy-of-understanding.md)
- Next section: [2.6.2 What is at stake?](/papers/foundation-models/2-6-2-what-is-at-stake.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
