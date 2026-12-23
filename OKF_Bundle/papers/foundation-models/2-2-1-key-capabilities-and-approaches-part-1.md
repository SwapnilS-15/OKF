---
type: Paper Section
title: "2.2.1 Key capabilities and approaches. (part 1 of 2)"
description: "Foundation Models report, 2 CAPABILITIES › 2.2 Vision › 2.2.1 Key capabilities and approaches. (part 1 of 2), pp. 29–30."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["2 CAPABILITIES", "2.2 Vision", "2.2.1 Key capabilities and approaches."]
pages: [29, 30]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=29"
    title: "On the Opportunities and Risks of Foundation Models, pp. 29–30"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 2.2.1 Key capabilities and approaches. (part 1 of 2)

*On the Opportunities and Risks of Foundation Models › 2 CAPABILITIES › 2.2 Vision › 2.2.1 Key capabilities and approaches. · pp. 29–30*

[p. 29]

At a high-level, computer vision is the core sub-field of artificial intelligence that explores ways to endow machines with the capacity to interpret and understand the visual world. It encompasses a multitude of tasks, sub-domains and downstream applications, where the community has made continual progress over the last several decades [Zamir et al. 2018]. A selection of example tasks: (1) semantic understanding tasks, which aim to discover the properties and relations among entities within visual scenes; these include image classification, object detection, semantic segmentation, action recognition, and scene graph generation, among others [e.g., Krizhevsky et al. 2012; He et al. 2016a; Krishna et al. 2017; Russakovsky et al. 2015; Krizhevsky et al. 2009; Kay et al. 2017; Lin et al. 2014]. (2) geometric, motion and 3D tasks, seeking to represent the geometry, pose and structure

16This, of course, is a coarse selection: please see the categories at the annual conference on Computer Vision and Pattern Recognition (CVPR) for a more complete (but evolving) picture of the tasks in the field.

[p. 30]

of still or moving objects, and include tasks of depth estimation, structure-from-motion, surface normal detection, curvature line and keypoint estimation, to name a few [e.g., Laina et al. 2016; Agarwal et al. 2011; Wang et al. 2015a; Zamir et al. 2018; Ullman 1979]. (3) multimodal integration tasks, combining semantic and geometric understanding with other modalities such as natural language; these include, for instance, visual question answering, image captioning, and instruction following [e.g., Antol et al. 2015; Chen et al. 2015b; Anderson et al. 2018; Goyal et al. 2017b; Hudson and Manning 2019b; Johnson et al. 2017; Luo et al. 2020; Akbari et al. 2021; Huang et al. 2021c; Tsimpoukelli et al. 2021]. We highlight a subset of traditional core tasks in Figure 7.

The predominant paradigm for addressing these tasks, driven by the emergence of ImageNet [Deng et al. 2009] during the early 2010s, tends to center around a familiar core idea: First, pretrain a model on a large collection of carefully annotated data [Russakovsky et al. 2015] with a fully supervised training task, like image classification. Then, adapt the model downstream on taskspecific datasets and domains [Lin et al. 2014; Chen et al. 2015b; Antol et al. 2015] by fine-tuning to reach state-of-the-art performance [Krizhevsky et al. 2012; Simonyan and Zisserman 2015; He et al. 2016a; Xu and Saenko 2016]. This notion of pretraining followed by adaptation persists in the definitions we consider now for foundation models (§1: introduction). The limitations of this fully supervised paradigm motivate the transition to foundation models: the reliance on external supervised annotations constrains the upper bound capability of previous approaches to capture the diverse spectrum of visual inputs in a scalable, robust and generalizable manner. Recent developments in the domain of visual synthesis and unsupervised learning offer a compelling alternative. GANs, for instance, learn to generate visual content of high fidelity, realism and diversity, by featuring two competing networks of a generator and a discriminator that can supervise one another from image collections alone [e.g., Goodfellow et al. 2014; Hudson and Zitnick 2021]. Other neural models infer the visual properties of objects and scenes without explicitly annotated supervision, by employing variational auto-encoding, contrastive learning or other self-supervised techniques [e.g., Kingma and Welling 2014; Chen et al. 2020c; He et al. 2020]. For instance, He et al. [2021] build upon prior work on representation learning with masked image encoding [e.g., Pathak et al. 2016; Vincent et al. 2008] by, in part, combining recent advancements in flexible architectures (e.g., vision transformers [Dosovitskiy et al. 2021; Zhai et al. 2021]) with increased scaling.

## Links

- Continues in: [2.2.1 Key capabilities and approaches. (part 2)](/papers/foundation-models/2-2-1-key-capabilities-and-approaches-part-2.md)
- Parent section: [2.2 Vision](/papers/foundation-models/2-2-vision-part-1.md)
- Previous section: [2.2 Vision](/papers/foundation-models/2-2-vision-part-2.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
