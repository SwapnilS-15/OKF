---
type: Paper Section
title: "E.3.2 Synthetic Reasoning (Natural)"
description: "HELM, E Targeted evaluations › E.3 Reasoning › E.3.2 Synthetic Reasoning (Natural), pp. 147–148."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["E Targeted evaluations", "E.3 Reasoning", "E.3.2 Synthetic Reasoning (Natural)"]
pages: [147, 148]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=147"
    title: "Holistic Evaluation of Language Models, pp. 147–148"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# E.3.2 Synthetic Reasoning (Natural)

*Holistic Evaluation of Language Models › E Targeted evaluations › E.3 Reasoning › E.3.2 Synthetic Reasoning (Natural) · pp. 147–148*

[p. 147]

**Scenario Description.** Synthetic Reasoning (Natural) is a reasoning scenario that features logical deductions based on synthetic rules and facts. As an example, an input of rules and facts look like this:

Rules:

If a cow is weak, then the cow is small. If a cow is hot, then the cow is purple. If a cow is beautiful and slow, then the cow is bad. If a cow is old, then the cow is cold. If a cow is green and red, then the cow is strong.

Fact: A cow is smart and hot.

With the following question: “The following can be determined about the cow:” and the desired output: “The cow is purple.”. In general, for this scenario, inputs will include 5 conditional statements as rules, and a sentence describing a few known attributes as fact. The outputs is a sentence similar to the fact, but only containing attributes that can be deduced based on the given rules and fact. We provide three level of difficulties. For easy, we assume that the subject and any attributes match exactly in any rules and facts. For medium, rule subjects may be broader classes (e.g. animal instead of dog). For hard, rule attributes may also be broader classes (e.g. cold instead of frigid). Accuracy for this scenario is measured using intersection over union of the set of deduced attributes.

**Data.** We generate the data on the fly using a template and a selected list of subjects and attributes.

**Pre-processing.** No special pre-processing is performed beyond tokenization.

**Data Resources.** We created the dataset ourselves, with inspiration from (Clark et al., 2020).

E.3.3 bAbI

**Scenario Description. bAbI** is a reasoning scenario that features questions over stories simulating characters interacting with items in a house. As an example, an input for the stories looks like: “Daniel went to the kitchen. Sandra grabbed the apple. Sandra went back to the kitchen...”, with the following question: “Where is the apple?” and the desired output: “kitchen”. In general, for this scenario, inputs will include several dozens of short sentences and the outputs are single-word and refer to objects, characters, locations, or yes/no answers. Accuracy for this scenario is measured using exact matching.

**Data.** Weston et al. (2015) created the dataset by simulating textual environments with characters traversing the rooms and performing actions over the items. The dataset has 10k training examples 1k testing examples with inputs on average being 300 tokens and outputs on average being a single token, based on the GPT-2 tokenizer.

**Pre-processing.** No special pre-processing is performed beyond tokenization, with the exception of task 19, where the answers mapped from the original abbreviated versions: “n, w” to the direction names “north west”.

[p. 148]

**Data Resources.** We access the dataset at [https://research.facebook.com/downloads/babi/](https://research.facebook.com/downloads/babi/).Thedataset is made available through our benchmark. The dataset has a datasheet at [https://huggingface.co/datasets/babi\_qa](https://huggingface.co/datasets/babi_qa). Other resources on the dataset include (Kumar et al., 2016), (Weston, 2016) and (Dehghani et al., 2018).

## Links

- Previous section: [E.3.1 Synthetic Reasoning (Symbolic)](/papers/helm/e-3-1-synthetic-reasoning-symbolic-part-5.md)
- Next section: [E.3.4 Dyck Languages](/papers/helm/e-3-4-dyck-languages.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
