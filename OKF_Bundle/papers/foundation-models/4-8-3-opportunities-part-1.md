---
type: Paper Section
title: "4.8.3 Opportunities. (part 1 of 2)"
description: "Foundation Models report, 4 TECHNOLOGY › 4.8 Robustness to distribution shifts › 4.8.3 Opportunities. (part 1 of 2), pp. 111–112."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.8 Robustness to distribution shifts", "4.8.3 Opportunities."]
pages: [111, 112]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=111"
    title: "On the Opportunities and Risks of Foundation Models, pp. 111–112"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.8.3 Opportunities. (part 1 of 2)

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.8 Robustness to distribution shifts › 4.8.3 Opportunities. · pp. 111–112*

[p. 111]

Foundation models hold substantial promise as a general-purpose robustness intervention for distribution shifts and open new avenues for robustness research. We outline some opportunities and open questions below.

**Understanding foundation model representations.** Existing studies of the robustness of foundation models have been largely empirical, and there is little understanding of the mechanism behind gains in robustness. Sun et al. [2019b] hypothesize that pretrained representations bring disparate domains (such as ID and OOD distributions) closer together, which can in turn improve generalization from labeled ID data to OOD data [Ben-David et al. 2010]. Controlled experimentation on measuring the distance between domain representations with and without pretraining can elucidate this effect. There are initial promising directions in characterizing foundation model training (e.g., contrastive learning as a spectral graph decomposition [HaoChen et al. 2021a]) and their inductive biases [Saunshi et al. 2020a; Lee et al. 2020a; Zhang and Hashimoto 2020; Xie et al. 2020]. However these theories are limited and fail to address other empirically effective foundation models such as fully generative language models (e.g., GPT-3 [Brown et al. 2020] and image-GPT [Chen

[p. 112]

et al. 2020d]). Further understanding how these inductive biases are useful under distribution shift may lead to a more complete theory (§4.10: theory) of how foundation models improve robustness.

**Data augmentation in foundation model training.** While foundation models trained without knowledge of the downstream tasks can avoid some task-specific biases and often improve robustness, certain statistical biases stemming from how the foundation model was trained may persist. As a concrete example, many contemporary self-supervision algorithms are heavily dependent on choosing an appropriate set of data augmentations [Chen et al. 2020c], which in turn confers different types of robustness in the adaptation phase. For instance, Xiao et al. [2021] show that a foundation model for vision trained with contrastive learning on rotation augmentations may improve OOD performance on adaptation tasks with rotation invariance, but may not improve robustness for tasks where OOD generalization requires other invariances. Further research into what types of data augmentations improve robustness for a wide range of downstream tasks — including data augmentations that are learned from data [Wong and Kolter 2020; Tamkin et al. 2021c] or designed to be generally applicable across data modalities [Verma et al. 2021] — will inform better foundation model training algorithms (§4.2: training).

**Encoding structure in foundation model training.** In general, exploring new ways of encoding known structure and invariances in the data is an important path forward for foundation model training. Many real-world tasks have additional metadata (e.g., spatial location coordinates, climate information from auxiliary satellites in our poverty prediction example), which may provide additional structure for OOD generalization (e.g., across geographic areas) [Xie et al. 2021a; Koh et al. 2021]. For example, Xie et al. [2021a] show that metadata can be used as targets for pretraining to improve downstream OOD accuracy. In language, modeling the tags in HTML data provides additional downstream-task-adjacent supervision, allows for new forms of prompting (e.g., filling in <title> tags for title suggestion), and improves data efficiency [Aghajanyan et al. 2021]. While current data augmentation methods encode hand-crafted knowledge, other avenues such as exploiting metadata could provide more automated ways of determining which structures and invariances to incorporate for foundation model training.

**Specialization vs. diversity in foundation model training data.** The choice of foundation model training data has downstream effects — training on a more diverse dataset is not always better for downstream performance than a more specialized foundation model [Cole et al. 2021; Chalkidis et al. 2020] (see §4.3: adaptation for a more detailed discussion). In some domains such as satellite images and specialized text topics, continued pretraining on the specialized domain improves the downstream performance significantly [Reed et al. 2021; Gururangan et al. 2020]. This is a potential source of tension: on one hand, we might want to train the foundation model on a large, diverse dataset in order to have more robust performance under distribution shifts, while on the other hand, we might need to specialize the foundation model to improve its in-distribution and out-of-distribution performance on downstream tasks. A better understanding of how specialization affects the in-distribution and out-of-distribution performance of foundation models will allow us to design and collect more effective foundation model training sets.

## Links

- Continues in: [4.8.3 Opportunities. (part 2)](/papers/foundation-models/4-8-3-opportunities-part-2.md)
- Parent section: [4.8 Robustness to distribution shifts](/papers/foundation-models/4-8-robustness-to-distribution-shifts.md)
- Previous section: [4.8.2 Persistent challenges.](/papers/foundation-models/4-8-2-persistent-challenges.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
