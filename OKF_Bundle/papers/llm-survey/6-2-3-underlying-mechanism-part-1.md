---
type: Paper Section
title: "6.2.3 Underlying Mechanism (part 1 of 2)"
description: "LLM Survey, 6 UTILIZATION › 6.2 In-Context Learning › 6.2.3 Underlying Mechanism (part 1 of 2), pp. 51–52."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["6 UTILIZATION", "6.2 In-Context Learning", "6.2.3 Underlying Mechanism"]
pages: [51, 52]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=51"
    title: "A Survey of Large Language Models, pp. 51–52"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 6.2.3 Underlying Mechanism (part 1 of 2)

*A Survey of Large Language Models › 6 UTILIZATION › 6.2 In-Context Learning › 6.2.3 Underlying Mechanism · pp. 51–52*

[p. 51]

After pre-training, LLMs can exhibit intriguing ICL capability without being updated. In what follows, we discuss two key questions about the ICL ability of LLMs, i.e., “how does pre-training affect the ICL ability” and “how do LLMs perform ICL during inference”.

**How Pre-Training Affects ICL?** ICL is first proposed in GPT-3 [55], and it has been shown that the ICL ability becomes more significant with a larger model size. Further, some studies reveal that small-scale PLMs can also demonstrate a strong ICL ability by continual pre-training [492] or fine-tuning [493] on specially designed training tasks, which typically involve additional task examples in the input during the training process. It suggests that the design of training tasks is an important influence factor on the ICL capability of LLMs. Besides training tasks, recent studies have also investigated the relationship between ICL and pre-training corpora [490, 494]. For example, ICL can be theoretically explained as the product of pre-training on documents that exhibit long-range coherence [490]. Further, another study [494] theoretically analyzes that when scaling parameters and data, LLMs based on next-word prediction can emerge the ability of ICL by learning from the compositional structure (e.g., how words and phrases are combined to form larger linguistic units like sentences) present in language data.

**How LLMs Perform ICL?** At the inference stage, researchers focus on analyzing how the ICL capability operates based on given demonstrations since no explicit learning or updating is involved. According to the discussion in [495], there are two main ways for LLMs to utilize demonstrations: task recognition and task learning.

• Task recognition. In the first way, LLMs recognize the task from demonstrations and utilize the prior knowledge

obtained from pre-training to solve new test tasks. A Probably Approximately Correct (PAC) framework [496] has been proposed to assess the learnability of ICL. It assumes that there exists a latent variable representing the task in the pre-training data, and LLMs have been shown to be capable of capturing this variable from demonstrations, enabling them to recognize the task in ICL. Also, the interpretation of ICL as task recognition is supported by several empirical studies [480, 497]. For example, it has been observed that replacing the inputs or labels of demonstrations with random ones sampled from the input or label space does not seriously hurt the performance of LLMs, indicating that LLMs mainly recognize the target task from demonstrations instead of learning from them [480, 495]. Similarly, LLMs can exhibit decent performance even if the prompt template is irrelevant or misleading [497].

• Task learning. In the second way, LLMs learn new tasks unseen in the pre-training stage only through demonstrations. Specially, task learning is analyzed mainly from the perspective of gradient descent and considered as implicit fine-tuning [65, 498]. Then, ICL can be explained as follows: by means of forward computation, LLMs generate metagradients with respect to demonstrations and implicitly perform gradient descent via the attention mechanism. Experiments also show that certain attention heads in LLMs are capable of performing task-agnostic atomic operations (e.g., copying and prefix matching), which are closely related to the ICL ability [499]. Furthermore, some studies abstract ICL as an algorithm learning process [500]. For example, the authors in [500] find that LLMs essentially encode implicit models through their parameters during pre-training. With the examples provided in ICL, LLMs can implement learning algorithms such as gradient descent or directly compute the closed-form solution to update these models during forward computation. Under this explanation framework, it has been shown that LLMs can effectively learn simple linear functions and even some complex functions like deci-

[p. 52]

sion trees with ICL [500].

## Links

- Topic: [In-context learning (ICL)](/topics/in-context-learning.md)
- Continues in: [6.2.3 Underlying Mechanism (part 2)](/papers/llm-survey/6-2-3-underlying-mechanism-part-2.md)
- Parent section: [6.2 In-Context Learning](/papers/llm-survey/6-2-in-context-learning.md)
- Previous section: [6.2.2 Demonstration Design](/papers/llm-survey/6-2-2-demonstration-design-part-2.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
