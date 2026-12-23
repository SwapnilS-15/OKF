---
type: Paper Section
title: "4.2.2 Design trade-offs in current SSL methods. (part 1 of 2)"
description: "Foundation Models report, 4 TECHNOLOGY › 4.2 Training › 4.2.2 Design trade-offs in current SSL methods. (part 1 of 2), pp. 82–83."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.2 Training", "4.2.2 Design trade-offs in current SSL methods."]
pages: [82, 83]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=82"
    title: "On the Opportunities and Risks of Foundation Models, pp. 82–83"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.2.2 Design trade-offs in current SSL methods. (part 1 of 2)

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.2 Training › 4.2.2 Design trade-offs in current SSL methods. · pp. 82–83*

[p. 82]

Current self-supervised learning (SSL) methods for training foundation models are diverse, but what unites them is that they produce prediction problems from unlabeled data without the need for human annotators. SSL objectives manufacture a rich training signal from this data through carefully-designed constraints, either on the data itself (e.g., redacting or noising) or on the way the model is able to represent or process the data (e.g., latent bottlenecks). At some level, these constraints “bake in" the kinds of capabilities desired when adapting models to downstream tasks (§4.3: adaptation).

Here, we describe three important design choices that current models explore, along with their respective tradeoffs in terms of their resulting capabilities.

**At what level of abstraction should we model?** A fundamental question is what the input representation of a foundation model should be. One option is to model the input at the level of raw bytes. However, this high dimensionality may cause the model to focus on predicting less semantic aspects of the input, slowing the rate at which it acquires more generally-useful capabilities. These approaches also become intractable when training models like transformers [Vaswani et al. 2017] whose compute costs grow quadratically with the input size. Another option is to use domain knowledge to reduce the input space of a model — such strategies include patch embeddings [Dosovitskiy et al. 2020] as well as fixed or learned tokenization [Schuster and Nakajima 2012; Sennrich et al. 2016; Kudo and Richardson 2018; van den Oord et al. 2017; Ramesh et al. 2021]. These methods may alleviate some challenges facing generative approaches, but have the trade-off that they may jettison possibly-useful information in the input. The choice of a continuous vs discrete input also has trade-offs for adaptation (§4.3: adaptation); more work is needed to capture the benefits of both approaches.

**Generative vs discriminative models** Generative training approaches are conceptually elegant yet powerful — they train models to learn joint or conditional distributions over training inputs. Two major families of generative foundation models include autoregressive foundation models [van den Oord et al. 2016; Radford and Narasimhan 2018; Chen et al. 2020d; Yang et al. 2019; Ramesh et al. 2021], which generate inputs piece by piece, and denoising foundation models [Devlin et al. 2019; Raffel et al. 2019] which corrupt and then recover the inputs. The specific kind of generation performed in the training process determines what kind of interactivity is available

(§4.6: data), which continues to be a major challenge for many domains, including robotics (§2.3: robotics) and low-resource languages (§2.1: language)

49For example, the causal language modeling objective used to train GPT-3 [Brown et al. 2020] enabled conditioning it via prefixes. And the color jitter augmentations used during contrastive learning [Chen et al. 2020c] encourage invariance to properties not thought to be useful for downstream tasks. Better understanding how the particular choice and structure of these constraints influences the capabilities acquired by the model is an important area for future work (§4.10: theory).

50e.g., blades of grass, audio compression artifacts, or spellings of words

51See §2.2: vision and §4.1: modeling for discussions of training costs for high-dimensional sequences, such as images and video

52For example, tokenizing text may make it harder to learn rhymes, puns, or other tasks that benefit from character-level information [Branwen 2020]

[p. 83]

during adaptation (see §2.5: interaction and §4.3: adaptation), and future models may enable an even richer set of interactions.

While generative training approaches have their benefits, several discriminative approaches have also recently gained traction. These methods do not enable generation-based interaction, yet they may enable more efficient learning for classification- or regression-based tasks in high-dimensional continuous settings like images, audio, and video. Most of these methods output vectors for (parts of) inputs, which are trained to be similar for different “views” of an input [Wu et al. 2018; van den Oord et al. 2018; Chen et al. 2020c; He et al. 2020; Grill et al. 2020; Caron et al. 2021; Zhang et al. 2020a; Radford et al. 2021] or used to predict whether parts of inputs are real or fake [Clark et al. 2020; Iida et al. 2021]. Better understanding the trade-offs between generative and discriminative training, as well as capturing the best of both approaches, remain interesting avenues for future study.

## Links

- Topic: [Self-supervised pre-training](/topics/self-supervised-pretraining.md)
- Continues in: [4.2.2 Design trade-offs in current SSL methods. (part 2)](/papers/foundation-models/4-2-2-design-trade-offs-in-current-ssl-methods-part-2.md)
- Parent section: [4.2 Training](/papers/foundation-models/4-2-training.md)
- Previous section: [4.2.1 Goals of training objectives.](/papers/foundation-models/4-2-1-goals-of-training-objectives.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
