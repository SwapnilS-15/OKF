---
type: Paper Section
title: "1.1 Emergence and homogenization (part 1 of 3)"
description: "Foundation Models report, 1 INTRODUCTION › 1.1 Emergence and homogenization (part 1 of 3), pp. 3–4."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["1 INTRODUCTION", "1.1 Emergence and homogenization"]
pages: [3, 4]
part: [1, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=3"
    title: "On the Opportunities and Risks of Foundation Models, pp. 3–4"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 1.1 Emergence and homogenization (part 1 of 3)

*On the Opportunities and Risks of Foundation Models › 1 INTRODUCTION › 1.1 Emergence and homogenization · pp. 3–4*

[p. 3]

The significance of foundation models can be summarized by two words: emergence and homogenization. Emergence means that the behavior of a system is implicitly induced rather than explicitly constructed; it is both the source of scientific excitement and anxiety about unanticipated consequences. Homogenization indicates the consolidation of methodologies for building machine learning systems across a wide range of applications; it provides strong leverage towards many tasks but also creates single points of failure. To better appreciate emergence and homogenization, let us reflect on their rise in AI research over the last 30 years.

Fig. 1. The story of AI has been one of increasing emergence and homogenization. With the introduction of

machine learning, how a task is performed emerges (is inferred automatically) from examples; with deep learning, the high-level features used for prediction emerge; and with foundation models, even advanced functionalities such as in-context learning emerge. At the same time, machine learning homogenizes learning algorithms (e.g., logistic regression), deep learning homogenizes model architectures (e.g., Convolutional Neural Networks), and foundation models homogenizes the model itself (e.g., GPT-3).

**Machine learning.** Most AI systems today are powered by machine learning, where predictive models are trained on historical data and used to make future predictions. The rise of machine learning within AI started in the 1990s, representing a marked shift from the way AI systems were built previously: rather than specifying how to solve a task, a learning algorithm would induce it based on data — i.e., the how emerges from the dynamics of learning. Machine learning also

We chose the term foundation models to capture the unfinished yet important status of these models — see §1.1.1: naming for further discussion of the name.

[p. 4]

represented a step towards homogenization: a wide range of applications could now be powered by a single generic learning algorithm such as logistic regression.

Despite the ubiquity of machine learning within AI, semantically complex tasks in natural language processing (NLP) and computer vision such as question answering or object recognition, where the inputs are sentences or images, still required domain experts to perform “feature engineering” — that is, writing domain-specific logic to convert raw data into higher-level features (e.g., SIFT [Lowe 1999] in computer vision) that were more suitable for popular machine learning methods.

**Deep learning.** Around 2010, a revival of deep neural networks under the moniker of deep learning [LeCun et al. 2015] started gaining traction in the field of machine learning. Deep learning was fueled by larger datasets, more computation (notably, the availability of GPUs), and greater audacity. Deep neural networks would be trained on the raw inputs (e.g., pixels), and higher-level features would emerge through training (a process dubbed “representation learning”). This led to massive performance gains on standard benchmarks, for example, in the seminal work of AlexNet [Krizhevsky et al. 2012] on the ImageNet dataset [Deng et al. 2009]. Deep learning also reflected a further shift towards homogenization: rather than having bespoke feature engineering pipelines for each application, the same deep neural network architecture could be used for many applications.

**Foundation models.** Foundation models have taken shape most strongly in NLP, so we focus our story there for the moment. That said, much as deep learning was popularized in computer vision but exists beyond it, we understand foundation models as a general paradigm of AI, rather than specific to NLP in any way. By the end of 2018, the field of NLP was about to undergo another seismic change, marking the beginning of the era of foundation models. On a technical level, foundation models are enabled by transfer learning [Thrun 1998] and scale. The idea of transfer learning is to take the “knowledge” learned from one task (e.g., object recognition in images) and apply it to another task (e.g., activity recognition in videos). Within deep learning, pretraining is the dominant approach to transfer learning: a model is trained on a surrogate task (often just as a means to an end) and then adapted to the downstream task of interest via fine-tuning.

Transfer learning is what makes foundation models possible, but scale is what makes them powerful. Scale required three ingredients: (i) improvements in computer hardware — e.g., GPU throughput and memory have increased 10× over the last four years (§4.5: systems); (ii) the development of the Transformer model architecture [Vaswani et al. 2017] that leverages the parallelism of the hardware to train much more expressive models than before (§4.1: modeling); and (iii) the availability of much more training data.

## Links

- Topic: [Emergent abilities](/topics/emergent-abilities.md)
- Topic: [Foundation model](/topics/foundation-model.md)
- Topic: [Homogenization](/topics/homogenization.md)
- Topic: [Scaling laws](/topics/scaling-laws.md)
- Topic: [Transformer architecture](/topics/transformer.md)
- Continues in: [1.1 Emergence and homogenization (part 2)](/papers/foundation-models/1-1-emergence-and-homogenization-part-2.md)
- Parent section: [1 INTRODUCTION](/papers/foundation-models/1-introduction.md)
- Subsection: [1.1.1 Naming.](/papers/foundation-models/1-1-1-naming.md)
- Previous section: [1 INTRODUCTION](/papers/foundation-models/1-introduction.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
