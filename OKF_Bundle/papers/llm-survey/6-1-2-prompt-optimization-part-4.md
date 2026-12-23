---
type: Paper Section
title: "6.1.2 Prompt Optimization (part 4 of 5)"
description: "LLM Survey, 6 UTILIZATION › 6.1 Prompting › 6.1.2 Prompt Optimization (part 4 of 5), pp. 48–49."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["6 UTILIZATION", "6.1 Prompting", "6.1.2 Prompt Optimization"]
pages: [48, 49]
part: [4, 5]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=48"
    title: "A Survey of Large Language Models, pp. 48–49"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 6.1.2 Prompt Optimization (part 4 of 5)

*A Survey of Large Language Models › 6 UTILIZATION › 6.1 Prompting › 6.1.2 Prompt Optimization · pp. 48–49*

[p. 48]

ally demanding for ever larger models, and may not be feasible for API-based model calls (e.g., ChatGPT). Therefore, another line of work aims to directly edit existing prompts based on the task performance. Specifically, GPS [466] borrows an idea from the genetic algorithm and proposes a genetic prompt search method that utilizes a language model (i.e., T5) to edit prompts by taking the cloze task form. In addition to model based edit methods, human-defined operations can be also employed for prompt editing [467], including delete, swap, paraphrase, and addition. Based on these operations, they iteratively edit the prompts and greedily search for the best prompt guided by the model performance on a small pool of examples.

[p. 49]

• LLM-based approaches. Due to the exceptional capacities of LLMs, an increasing number of studies directly leverage LLMs as prompt generator [468–475]. Specifically, APE [468] utilizes an LLM to generate initial prompts, then selects the best prompt with the highest accuracy, and finally improves the best candidate through an iterative Monte Carlo search method. However, this method does not effectively constrain the prompt search space, which might likely lead to unstable results. To achieve good performance and fast convergence, one line of work utilizes heuristic methods (e.g., evolutionary algorithms [473, 474] and adversarial learning [475]) for prompt optimization. Another line of work draws an analogy to gradient-based model optimizers for LLM-based prompt optimization. For example, APO [469] instructs the LLM to generate text feedback on how to refine an old prompt into new improved prompts and then execute textual gradient descent. However, their search in the prompt space might be inefficient without fully considering the whole refinement trace of previous prompts, thus potentially leading to sub-optimal results. Therefore, some recent studies [470, 471] incorporate the previous prompts with their scores to instruct LLMs for progressively generating better new prompts. To further design formalized guidelines about the design of prompt optimizers, GPO [472] conducts a systematic analogy for LLM-based prompt optimizers with gradient-based model optimizers. It further develops a more formal LLM-based prompt optimization framework, which extensively borrows the idea of machine learning optimization. Specifally, it retrieves relevant prompts from the previous prompts and utilizes the generation-based refinement strategy to perform the update. In order to avoid large variation at each iteration, GPO further adopts a cosine-based decay strategy to control the edit distance. However, these approaches still struggle in exploring the vast space of effective prompts. Inspired by human-like trial-and-error, prompt optimization is further formulated as a strategic planning problem [476] and uses Monte Carlo tree search to navigate the vast prompt space.

**Continuous Prompt Optimization.** Different from discrete prompts, continuous prompts consist of a set of continuous embeddings, which can be directly optimized through the gradient update based on the loss of downstream tasks. Note that continuous prompt optimization has been mainly studied in PLMs, but draws limited attention in era of LLMs due to their massive magnitudes of parameters. We include the discussion of this part for content completeness. In prior work, most studies typically rely on supervised learning to train continuous prompts based on task data. Furthermore, in data-scarce scenarios, transfer learning methods can be employed to alleviate the lack of labeled data on target tasks. These two approaches are detailed below.

• Prompt learning with sufficient data. In this approach, most existing methods regard continuous prompts as trainable model parameters and then leverage supervised learning to optimize the continuous prompts by minimizing the cross-entropy loss based on sufficient downstream task data [404, 405, 409, 477]. As discussed in Section 5.3.1, prefix tuning [404] prepends a sequence of prefixes (i.e., a set of trainable continuous vectors) to each Transformer

layer in language models, while prompt tuning [405] only incorporates trainable prompt vectors at the input layer. By fixing the large-scale parameters of LLMs and only tuning continuous prompt vector, this kind of approaches can be extremely parameter-efficient (Section 5.3). However, these approaches are typically independent of the inputs, lacking sufficient consideration of input semantics. Therefore, the authors in [477] propose context tuning, where the continuous prompts are derived based on the input text and learned through the downstream task losses.

## Links

- Previous part: [6.1.2 Prompt Optimization (part 3)](/papers/llm-survey/6-1-2-prompt-optimization-part-3.md)
- Continues in: [6.1.2 Prompt Optimization (part 5)](/papers/llm-survey/6-1-2-prompt-optimization-part-5.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
