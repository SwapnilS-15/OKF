---
type: Paper Section
title: "4.2.5 Summary and Discussion"
description: "LLM Survey, 4 PRE-TRAINING › 4.2 Architecture › 4.2.5 Summary and Discussion, pp. 27–28."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["4 PRE-TRAINING", "4.2 Architecture", "4.2.5 Summary and Discussion"]
pages: [27, 28]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=27"
    title: "A Survey of Large Language Models, pp. 27–28"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.2.5 Summary and Discussion

*A Survey of Large Language Models › 4 PRE-TRAINING › 4.2 Architecture › 4.2.5 Summary and Discussion · pp. 27–28*

[p. 27]

The choice of architecture and pre-training tasks may incur different inductive biases for LLMs, which would lead to different model capacities. In this part, we discuss one open issue about the architecture choice for LLMs.

[p. 28]

Why does Predicting the Next Word Works?

The essence of decoder-only architecture is to accurately predict the next word for reconstructing the pre-training data. Till now, there has been no formal study that theoretically demonstrates its advantage over other architectures. An interesting explanation was from Ilya Sutskever during the interview held by Jensen Huang. The original transcript from the interview was copied below:

Say you read a detective novel. It’s like complicated plot, a storyline, different characters, lots of events, mysteries like clues, it’s unclear. Then, let’s say that at the last page of the book, the detective has gathered all the clues, gathered all the people and saying, "okay, I’m going to reveal the identity of whoever committed the crime and that person’s name is". Predict that word....

Now, there are many different words. But predicting those words better and better, the understanding of the text keeps on increasing. GPT-4 predicts the next word better.

a. https://www.nvidia.com/en-us/on-demand/session/gtcspring23-S52092/

b. https://lifearchitect.ai/ilya/

**Architecture Choice**. In earlier literature of pre-trained language models, there are lots of discussions on the effects of different architectures [29, 89]. However, most LLMs are developed based on the causal decoder architecture, and there still lacks a theoretical analysis on its advantage over the other alternatives. Next, we briefly summarize existing discussions on this issue.

• By pre-training with the LM objective, it seems that causal decoder architecture can achieve a superior zeroshot and few-shot generalization capacity. Existing research has shown that without multi-task fine-tuning, the causal decoder has better zero-shot performance than other architectures [29]. The success of GPT-3 [55] has demonstrates that the large causal decoder model can be a good fewshot learner. In addition, instruction tuning and alignment tuning discussed in Section 5 have been proven to further enhance the capability of large causal decoder models [66, 67, 69].

• Scaling law has been widely observed in causal decoders. By scaling the model size, the dataset size, and the total computation, the performance of causal decoders can be substantially improved [30, 55]. Thus, it has become an important strategy to increase the model capacity of the causal decoder via scaling. However, more detailed investigation on encoder-decoder models is still lacking, and more efforts are needed to investigate the performance of encoder-decoder models at a large scale.

More research efforts about the discussions on architec-

tures and pre-training objectives are in need to analyze how the choices of the architecture and pre-training tasks affect the capacity of LLMs, especially for encoder-decoder architectures. Despite the effectiveness of decoder-only architecture, it is also suggested to make more diverse exploration on architecture design. Besides the major architecture, the detailed configuration of LLM is also worth attention, which has been discussed in Section 4.2.2.

## Links

- Topic: [Transformer architecture](/topics/transformer.md)
- Parent section: [4.2 Architecture](/papers/llm-survey/4-2-architecture.md)
- Previous section: [4.2.4 Decoding Strategy](/papers/llm-survey/4-2-4-decoding-strategy-part-2.md)
- Next section: [4.3 Model Training](/papers/llm-survey/4-3-model-training.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
