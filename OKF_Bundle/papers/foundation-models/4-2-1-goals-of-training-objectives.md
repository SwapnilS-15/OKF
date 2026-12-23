---
type: Paper Section
title: "4.2.1 Goals of training objectives."
description: "Foundation Models report, 4 TECHNOLOGY › 4.2 Training › 4.2.1 Goals of training objectives., pp. 81–82."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.2 Training", "4.2.1 Goals of training objectives."]
pages: [81, 82]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=81"
    title: "On the Opportunities and Risks of Foundation Models, pp. 81–82"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.2.1 Goals of training objectives.

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.2 Training › 4.2.1 Goals of training objectives. · pp. 81–82*

[p. 81]

Here we outline some key goals for training algorithms in light of the recent rapid progress in these methods and models.

**Leveraging broad data.** The rise of self-supervised learning algorithms has unlocked the power of internet-scale datasets which would be intractable to annotate by hand. This kind of broad data comes in many forms, including images, audio recordings, and video (§2.2: vision); robotic and sensor data (§2.3: robotics); and text, either in isolation or paired with other modalities like images (§2.1: language). Because this data lacks external annotations, a major focus for researchers is designing bespoke self-supervised algorithms that leverage the unique structure within each kind of data to produce a training signal for a foundation model.

**Domain completeness.** An important goal for foundation model training algorithms is to be domain complete, in the sense that solving the training task requires capabilities that are broadly useful for downstream tasks in the domain (see §2.1: language, §2.2: vision, §2.3: robotics). This property is crucial for the generality of a foundation model. For example, language modeling may require models to acquire capabilities as wide-ranging as coreference, sentiment and translation as the model learns to predict the next word in a document. In contrast, a supervised learning task like sentiment classification may lead to a more narrow set of capabilities (see §2.1: language). As important as this quality is, it is not obvious a priori what tasks will result in a domain complete capabilities, or even how to evaluate the full breadth of a model’s capabilities (see §4.4: evaluation and §4.10: theory).

**Scaling and compute efficiency.** Procedures for training foundation models must reliably convert data, a model architecture, and compute into a broadly capable model. To maximize the capability of a foundation model, we can identify the bottlenecks to this process and propose new training algorithms which remove them. The rise of self-supervised algorithms has made model size and compute resources increasingly salient bottlenecks [Kaplan et al. 2020; Henighan et al. 2020], leading to a shift where models are evaluated not solely on their capabilities but rather on the amount and kind of compute needed to reach those capabilities (§4.4: evaluation). The efficiency of training objectives can vary tremendously, laying in sharp relief how important the design of a training approach is to the emergence of powerful capabilities given a fixed compute budget. Thus, a major goal for training researchers is to design training objectives with a richer training signal, resulting in models which learn faster and attain stronger capabilities. One force aiding this development is the surprising predictability of how capabilities scale with different kinds of architectures, data

46We use “training" instead of pretraining to emphasize the primacy of the foundation model itself, and because some methods for adapting foundation models to downstream tasks do not involve any later stage of training.

47e.g., 4x for ELECTRA [Clark et al. 2020] vs BERT [Devlin et al. 2019], 12x for contrastive vs generative approaches to CLIP training [Radford et al. 2021]

48Of course, a key goal for computer systems designers is to alleviate compute as a bottleneck for training (see §4.5: systems) And the choice of a training method is ultimately also constrained by the availability of diverse, high-quality data

[p. 82]

sizes, and compute [Hestness et al. 2017; Kaplan et al. 2020], a striking phenomenon which enables model developers to make choices based on clearer trends instead of more costly random searches.

## Links

- Topic: [Self-supervised pre-training](/topics/self-supervised-pretraining.md)
- Parent section: [4.2 Training](/papers/foundation-models/4-2-training.md)
- Previous section: [4.2 Training](/papers/foundation-models/4-2-training.md)
- Next section: [4.2.2 Design trade-offs in current SSL methods.](/papers/foundation-models/4-2-2-design-trade-offs-in-current-ssl-methods-part-1.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
