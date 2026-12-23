---
type: Paper Section
title: "2.1 Background for LLMs (part 1 of 5)"
description: "LLM Survey, 2 OVERVIEW › 2.1 Background for LLMs (part 1 of 5), pp. 4–5."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["2 OVERVIEW", "2.1 Background for LLMs"]
pages: [4, 5]
part: [1, 5]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=4"
    title: "A Survey of Large Language Models, pp. 4–5"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 2.1 Background for LLMs (part 1 of 5)

*A Survey of Large Language Models › 2 OVERVIEW › 2.1 Background for LLMs · pp. 4–5*

[p. 4]

Typically, large language models (LLMs) refer to Transformer language models that contain hundreds of billions (or more) of parameters, which are trained on massive text data [32], such as GPT-3 [55], PaLM [56], Galactica [35], and LLaMA [57]. LLMs exhibit strong capacities to understand natural language and solve complex tasks (via text generation). To have a quick understanding of how LLMs work, this part introduces the basic background for LLMs, including scaling laws, emergent abilities and key techniques.

**Formulation of Scaling Laws for LLMs**. Currently, LLMs are mainly built upon the Transformer architecture [22], where multi-head attention layers are stacked in a very deep neural network. Existing LLMs adopt similar Transformer architectures and pre-training objectives (e.g., language modeling) as small language models. However, LLMs significantly extend the model size, data size, and total compute (orders of magnification). Extensive research has

parameter scale for LLMs, since the model capacity is also related to data size and total compute. In this survey, we take a slightly loose definition of LLMs, and mainly focus on discussing language models with a model size larger than 10B.

shown that scaling can largely improve the model capacity of LLMs [26, 55, 56]. Thus, it is useful to establish a quantitative approach to characterizing the scaling effect. Next, we introduce two representative scaling laws for Transformer language models [30, 34].

• KM scaling law. In 2020, Kaplan et al. [30] (the OpenAI team) firstly proposed to model the power-law relationship of model performance with respective to three major factors, namely model size (N), dataset size (D), and the amount of training compute (C), for neural language models. Given a compute budget c, they empirically presented three basic formulas for the scaling law:

L(D) =

L(C) =

where L(·) denotes the cross entropy loss in nats, and a follow-up study [58] from OpenAI has shown that the language modeling loss can be decomposed into two parts, namely irreducible loss (the entropy of the true data distribution) and reducible loss (an estimate of the KL divergence between the true and model distributions). The three laws were derived by fitting the model performance with varied data sizes (22M to 23B tokens), model sizes (768 to 1.5B non-embedding parameters) and training compute, under some assumptions (e.g., the analysis of one factor should be not bottlenecked by the other two factors). They showed that the model performance has a strong dependence relation on the three factors.

• Chinchilla scaling law. As another representative study, Hoffmann et al. [34] (the Google DeepMind team) proposed an alternative form for scaling laws to instruct the computeoptimal training for LLMs. They conducted rigorous experiments by varying a larger range of model sizes (70M to 16B) and data sizes (5B to 500B tokens), and fitted a similar scaling law yet with different coefficients as below [34]:

where E = 1.69, A = 406.4, B = 410.7, α = 0.34 and β = 0.28. By optimizing the loss L(N, D) under the constraint C ≈ 6ND, they showed that the optimal allocation of compute budget to model size and data size can be derived as follows:

where a = α α+β , b = β α+β and G is a scaling coefficient that can be computed by A, B, α and β. As analyzed in [34],

original paper, we took the last names of the two co-first authors to name this scaling law.

embedding parameters, the number of training tokens and the number of FP-days, respectively. According to the original paper [30], Cc and C should be denoted by Cmin and Cmin, corresponding to the optimal c use of compute. We use the simplified notations for ease of discussions.

4. In existing literature, there is no formal consensus on the minimum

5. Since there was not a model trained following this law in the

6. Here, Nc, Dc and Cc are measured in the number of non-

[p. 5]

given an increase in compute budget, the KM scaling law favors a larger budget allocation in model size than the data size, while the Chinchilla scaling law argues that the two sizes should be increased in equal scales, i.e., having similar values for a and b in Equation (3).

**Discussion on Scaling Laws**. After introducing the formulations, we continue to discuss scaling law in the following two aspects, to enhance its understanding:

## Links

- Topic: [Large language model (LLM)](/topics/large-language-model.md)
- Topic: [Scaling laws](/topics/scaling-laws.md)
- Continues in: [2.1 Background for LLMs (part 2)](/papers/llm-survey/2-1-background-for-llms-part-2.md)
- Parent section: [2 OVERVIEW](/papers/llm-survey/2-overview.md)
- Previous section: [2 OVERVIEW](/papers/llm-survey/2-overview.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
