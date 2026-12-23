---
type: Paper Section
title: "J.1 Formatting test instances"
description: "HELM, J Adaptation › J.1 Formatting test instances, pp. 160–161."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["J Adaptation", "J.1 Formatting test instances"]
pages: [160, 161]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=160"
    title: "Holistic Evaluation of Language Models, pp. 160–161"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# J.1 Formatting test instances

*Holistic Evaluation of Language Models › J Adaptation › J.1 Formatting test instances · pp. 160–161*

[p. 160]

**Language modeling.** For language modeling scenarios, the prompt is simply the input and there is no reference. Since documents in language modeling datasets are longer than the window size of the models we study, we tokenize documents using each model’s corresponding tokenizer and chunk the resulting token sequences according to the model’s window size. Following Gao et al. (2021a), we compute the perplexity metrics of each document separately and maximize the amount of context for each prediction by using as many tokens from the previous chunk as conditioning tokens as possible.

**Truncation.** As we describe for language modeling scenarios, it is possible that test instances for any scenario are longer than a model’s window size. For such instances, rather than chunking them as we do in language modeling, we truncate them so that they fit within the model’s context window.

**Multiple choice.** For multiple choice scenarios, each instance has several answer choices as references (usually with one marked as correct). In traditional approach to classification (e.g. a CNN trained to perform image classification on ImageNet (Deng et al., 2009)), a model would explicitly predict a distribution over answer choices (and, generally, the argmax of this distribution would be the model’s prediction). However, given the flexibility of the natural language interface of a language model, multiple choice classification can be implemented in several ways.

Prior work introduces two classes of approaches to address adaptation for multiple choice scenarios. The first is the separate approach employed by Brown et al. (2020), where each each choice each choice is independently scored by concatenating it with the question and computing its probability according to the LM. In this approach, the probabilities may be further calibrated by the probability the LM assigns to the answer choice alone. The second is the joint approach employed by Hendrycks et al. (2021c), where all the choices are concatenated with the question to form a prompt (e.g., “<question> A. <choice 1> B. <choice 2> Answer:”) and the LM predicts the choice index (e.g., A or B). This resembles how one might see a multiple choice question presented on an exam or test.

In §8.2: prompting-analysis, we conduct ablations to study how the choice of adaptation method for multiple choice scenarios influences performance, finding the choice leads to substantial changes in accuracy (among other metrics). For each multiple choice scenario, we provide a default adaptation method. To select this default, we follow prior work if prior work establishes one method as preferable. Otherwise, we default to the joint approach unless the answer choices are natural continuations of the input (e.g. **HellaSwag**), in which case we use the separate approach. We prefer the multiple choice approach for three reasons: (i)

116http://keg.cs.tsinghua.edu.cn/glm-130b/posts/glm-130b/

117https://github.com/yandex/YaLM-100B

[p. 161]

it requires one query per question as opposed to one query per answer choice, (ii) it enables the use of in-context training examples to improve performance, and (iii) it facilitates direct comparison of choices for the model, which handles choices like ’none of the above’ in a more sensible way.

## Links

- Parent section: [J Adaptation](/papers/helm/j-adaptation.md)
- Previous section: [J Adaptation](/papers/helm/j-adaptation.md)
- Next section: [J.2 Formatting the remainder of the prompt](/papers/helm/j-2-formatting-the-remainder-of-the-prompt.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
