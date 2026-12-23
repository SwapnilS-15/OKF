---
type: Paper Section
title: "5.1.2 Instruction Tuning Strategies (part 2 of 2)"
description: "LLM Survey, 5 POST-TRAINING OF LLMS › 5.1 Instruction Tuning › 5.1.2 Instruction Tuning Strategies (part 2 of 2), p. 33."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["5 POST-TRAINING OF LLMS", "5.1 Instruction Tuning", "5.1.2 Instruction Tuning Strategies"]
pages: [33, 33]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=33"
    title: "A Survey of Large Language Models, p. 33"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.1.2 Instruction Tuning Strategies (part 2 of 2)

*A Survey of Large Language Models › 5 POST-TRAINING OF LLMS › 5.1 Instruction Tuning › 5.1.2 Instruction Tuning Strategies · p. 33*

[p. 33]

**Multi-stage Instruction Tuning.** For instruction tuning, there are two kinds of important instruction data, namely task-formatted instructions and daily chat instructions. Generally, the former has a significantly larger volume than the latter. It is important to balance the training with the two kinds of instruction data. In addition to carefully mixing different instruction data, we can also adopt a multi-stage instruction tuning strategy [341], where LLMs are first finetuned with large-scale task-formatted instructions and subsequently fine-tuned on daily chat ones. To avoid the capacity forgetting issue, it is also useful to add an amount of taskformatted instructions at the second stage. Actually, such a multi-stage tuning strategy can be also applied to other settings for instruction tuning. For example, we can schedule different fine-tuning stages with progressively increased levels on difficulty and complexity, and gradually improve the capacities of LLMs to follow complex instructions.

**Other Practical Tricks.** In practice, there are also several useful strategies and tricks that are helpful to improve the fine-tuning performance of LLMs. We list several representative ones as follows:

• Efficient training for multi-turn chat data. Given a multi-turn chat example (the conversation between a user and chatbot), a straightforward fine-tuning way is to split it into multiple context-response pairs for training: a LLM is finetuned to generate the response based on the correspond-

ing context for all splits (i.e., at each utterance from the user). In such a fine-tuning way, it is apparent that there exist overlapping utterances in the split examples from a conversation. To save the training cost, Vicuna [152] has adopted an efficient way that feeds the whole conversation into the LLM, but relies on a loss mask that only computes the loss on the responses of the chatbot for training. It can significantly reduce the compute costs derived from the overlapped utterances.

• Establishing self-identification for LLM. To deploy LLMs for real-world applications, it is necessary to establish its identity and make LLMs aware of these identity information, such as name, developer and affiliation. A practical way is to create identity-related instructions for fine-tuning the LLM. It is also feasible to prefix the input with the self-identification prompt, e.g., “The following is a conversation between a human and an AI assistant called CHATBOTNAME, developed by DEVELOPER.”, where CHATBOTNAME and DE-VELOPER refer to the name and developer of the chatbot, respectively.

In addition to the above practical strategies and tricks, existing work has also used other tricks, e.g., concatenating multiple examples into a single sequence to approach the max length [353].

## Links

- Previous part: [5.1.2 Instruction Tuning Strategies (part 1)](/papers/llm-survey/5-1-2-instruction-tuning-strategies-part-1.md)
- Next section: [5.1.3 The Effect of Instruction Tuning](/papers/llm-survey/5-1-3-the-effect-of-instruction-tuning.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
