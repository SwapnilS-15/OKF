---
type: Paper Section
title: "8.1.4 Multimodal Large Language Model (part 1 of 3)"
description: "LLM Survey, 8 APPLICATIONS › 8.1 LLM for Research Community › 8.1.4 Multimodal Large Language Model (part 1 of 3), pp. 73–74."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["8 APPLICATIONS", "8.1 LLM for Research Community", "8.1.4 Multimodal Large Language Model"]
pages: [73, 74]
part: [1, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=73"
    title: "A Survey of Large Language Models, pp. 73–74"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 8.1.4 Multimodal Large Language Model (part 1 of 3)

*A Survey of Large Language Models › 8 APPLICATIONS › 8.1 LLM for Research Community › 8.1.4 Multimodal Large Language Model · pp. 73–74*

[p. 73]

In existing literature [826, 827], multimodal models mainly refer to the models that can process and integrate information of various modalities (e.g., text, image, and audio) from input, and further produce corresponding output in certain modalities. In this part, we mainly focus on the multimodal

extension of LLMs by enabling the information modeling of non-textual modalities, especially the vision modality, called multimodal large language models (MLLMs) [800]. To start our discussion, we specify the input to be text-image pairs and the output to be text responses. Similar discussions can be made for other modalities, e.g., language-audio models [828], which is beyond our scope here. In essence, MLLMs are developed by adapting the information from other modalities to the text modality, so as to leverage the excellent model capacities of LLMs that are learned based on world text. Typically, a MLLM comprises an image encoder for image encoding and a LLM for text generation, associated by a connection module that aligns vision and language representations. During generation, the image is first split into patches, and then transformed into patch embeddings by the image encoder and the connection module, to derive a visual representation that can be understood by the LLM. Subsequently, the patch embeddings and text embeddings are concatenated, and fed into the MLLM, allowing the language model to generate the response autoregressively. In the following, we will discuss the training, evaluation, and key points to develop capable MLLMs.

**Training Process.** The training process of the MLLM includes two major stages: vision-language alignment pre-training and visual instruction tuning.

• Vision-language alignment pre-training. To develop MLLMs, existing work mostly initializes the vision encoder and the LLM with pre-trained models [154, 155, 829]. These models retain excellent vision and language capacities, but span different semantic spaces. Thus, the goal of visionlanguage alignment pre-training (i.e., the first-stage training) is to align the vision encoder and the LLM through end-to-end training on large-scale image-text pairs [830, 831]. However, directly tuning these two models on image-text pairs may cause the degradation of the original representation capacities. To improve the alignment performance, it is crucial to design effective training strategies and select appropriate pre-training data [832, 833]. Existing work mainly employs the following strategies for cross-modality alignment: (1) if the number of image-text pairs is not sufficiently large (e.g., less than 1M), it is often suggested to only update the connection module [834]; (2) if the training data includes high-quality text corpora [835] or image-text pairs with fine-grained annotations [836], fine-tuning the LLM can be conducted to boost the performance; (3) if the number of image-text pairs is very large (e.g., about 1B), fine-tuning the vision encoder is also plausible [832, 833], but the benefit remains further verification.

• Visual instruction tuning. After vision-language pre-training, the second-stage training, i.e., visual instruction tuning, aims to improve the instruction-following and tasksolving abilities of MLLMs. Generally, the input of visual instruction tuning consists of an image and a task description, and the task is to generate a corresponding text output. To boost the performance, high-quality visual instruction data is key to eliciting and enhancing the abil-

also used to term such bimodal models that are developed based on LLMs. We use the naming of MLLMs in this part due to its wide use in existing literature.

44. In existing work, large vision language models (LVLMs) [664] are

[p. 74]

ities of MLLMs. Therefore, most studies are dedicated to constructing various visual instruction datasets. As the basic approaches, early studies construct visual instructions by distilling from GPT-4 [154] or reformulating vision-language task datasets [156]. To enhance the quality of instruction data, recent work further proposes improved strategies by increasing the instruction diversity [837], incorporating finegrained information (e.g., coordinate of objects) into the instruction [836], or synthesizing complex visual reasoning instructions [838].

**Evaluation of MLLM.** After introducing the approaches to developing MLLMs, we further discuss how to effectively assess the multimodal capabilities of MLLMs from the following three aspects.

## Links

- Topic: [Multimodality](/topics/multimodality.md)
- Continues in: [8.1.4 Multimodal Large Language Model (part 2)](/papers/llm-survey/8-1-4-multimodal-large-language-model-part-2.md)
- Parent section: [8.1 LLM for Research Community](/papers/llm-survey/8-1-llm-for-research-community.md)
- Previous section: [8.1.3 LLM for Recommender Systems](/papers/llm-survey/8-1-3-llm-for-recommender-systems-part-2.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
