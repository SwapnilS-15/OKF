---
type: Paper Section
title: "9.7.4 Hallucination Mitigation"
description: "LLM Survey, 9 ADVANCED TOPICS › 9.7 Hallucination › 9.7.4 Hallucination Mitigation, p. 92."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["9 ADVANCED TOPICS", "9.7 Hallucination", "9.7.4 Hallucination Mitigation"]
pages: [92, 92]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=92"
    title: "A Survey of Large Language Models, p. 92"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 9.7.4 Hallucination Mitigation

*A Survey of Large Language Models › 9 ADVANCED TOPICS › 9.7 Hallucination › 9.7.4 Hallucination Mitigation · p. 92*

[p. 92]

In practice, it is essential to effectively mitigate the hallucination behaviors of LLMs, to provide accurate and helpful responses. In this part, we will introduce several widelyused approaches for alleviating the hallucination, including human alignment, retrieval-augmented generation and improved decoding strategy.

**Human Alignment.** Hallucination mitigation is closely related to the honest criterion in “3H” standards for human alignment, and various alignment methods like RLHF can be adopted to mitigate the model hallucination. HaluEval 2.0 [1044] proposes to first collect hallucinated and non-hallucinated responses to train a reward model, and then fine-tune the LLM with the reward model’s feedback using RL algorithms. However, recent research shows that human preference data may lead LLMs to exhibit sycophantic behavior [1057], where models prioritize catering to human demands over maintaining truthfulness. Some work proposes to refine the annotation process of preference data, such as by aggregating multiple human preferences to improve feedback quality [1057] or fine-tuning LLMs on prompts where the truthfulness of a claim is independent of the user’s opinion [1058].

**Retrieval-Augmented Generation.** Providing LLMs with highly reliable external knowledge as context can help reduce hallucinations. RARR [1059] first generates multiple questions about the generated text, then retrieves web pages from Google Search as evidence, and finally, an editing model is employed if any disagreement is detected between the evidence and the generated text. LLM-Augmenter [661]

further expands the knowledge source to local databases, devising an agent framework to retrieve, consolidate, and generate feedback to the LLM for the final answer. Other research explores placing the retrieval process at different positions relative to the generation process. Verify-and-Edit [1060] proposes to perform the retrieval procedure after the generation process, allowing the original answer to be edited based on the retrieved documents. Furthermore, to help LLMs better handle complex tasks, IRCoT [1061] interleaves the knowledge retrieval process with CoT generation, where the retrieved documents guide the LLM in generating additional reasoning steps and CoT sentences assist in retrieving more relevant and diverse documents.

**Improved Decoding Strategy.** In addition to the above methods, hallucinations can also be mitigated by using improved decoding strategies. Typically, the internal states or knowledge of LLMs themselves can be exploited to reduce the hallucinations. DoLa [317] proposes that the lower layers of LLMs tend to assign higher probabilities to syntactically plausible words, while higher layers encode more factual knowledge. Therefore, DoLa devises a contrastive decoding strategy by subtracting the lower logits from the last layer’s logits and using the results for next-token prediction. ITI [1062] finds that specific attention heads show high linear probing accuracy and regards their activation as truth-correlated directions. During inference, certain heads’ activations would be shifted along these pivot directions. Some other work introduces external knowledge sources to aid the decoding process. CAD [1063] provides LLMs with extra context about the query, and then contrasts the output probabilities by those without using context, thereby adjusting the influence of the model’s prior knowledge. KCTS [878] applies an auxiliary knowledge classifier on top of the LLM to detect hallucinations, and uses its knowledge faithfulness score to reweight the token distribution.

## Links

- Topic: [Hallucination](/topics/hallucination.md)
- Topic: [Retrieval-augmented generation (RAG)](/topics/retrieval-augmented-generation.md)
- Parent section: [9.7 Hallucination](/papers/llm-survey/9-7-hallucination.md)
- Previous section: [9.7.3 Hallucination Detection](/papers/llm-survey/9-7-3-hallucination-detection.md)
- Next section: [9.8 Complex Reasoning](/papers/llm-survey/9-8-complex-reasoning.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
