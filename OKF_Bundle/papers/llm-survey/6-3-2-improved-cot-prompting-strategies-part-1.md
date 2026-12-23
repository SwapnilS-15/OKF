---
type: Paper Section
title: "6.3.2 Improved CoT Prompting Strategies (part 1 of 2)"
description: "LLM Survey, 6 UTILIZATION › 6.3 Chain-of-Thought Prompting › 6.3.2 Improved CoT Prompting Strategies (part 1 of 2), pp. 52–53."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["6 UTILIZATION", "6.3 Chain-of-Thought Prompting", "6.3.2 Improved CoT Prompting Strategies"]
pages: [52, 53]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=52"
    title: "A Survey of Large Language Models, pp. 52–53"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 6.3.2 Improved CoT Prompting Strategies (part 1 of 2)

*A Survey of Large Language Models › 6 UTILIZATION › 6.3 Chain-of-Thought Prompting › 6.3.2 Improved CoT Prompting Strategies · pp. 52–53*

[p. 52]

Despite the performance improvement in complex reasoning tasks, CoT prompting still suffers from problems like incorrect reasoning and instability. In this part, we first introduce how to design better CoT prompts and enhanced CoT generation strategies, and then introduce the extension of the basic chain structure of CoT. Figure 15 illustrates the evolution of representative CoT prompting strategies.

**Better Prompt Design.** Since CoT prompting relies on prompts to elicit the reasoning capabilities of LLMs, the design of prompts is critical to its performance. As a direct approach, it is shown that using diverse CoTs (i.e., multiple reasoning paths for each problem) can effectively enhance the performance [430]. Another intuitive idea is that prompts with more complex reasoning paths are more likely to elicit the reasoning ability of LLMs [426], which can result in higher accuracy in generating correct answers. However, all these approaches rely on annotated CoT datasets, which limits their use in practice. To overcome this limitation, magic instructions such as “Let’s think step by step” can be used to automatically construct CoTs by prompting LLMs [427].

**Enhanced CoT Generation.** Since LLMs are prone to producing incorrect reasoning steps and exhibiting instability in the generation process, there are a number of studies [429, 511] to improve the generation of CoT. In this part, we will introduce two typical approaches to enhancing the generation of CoT: sampling- and verification-based methods.

• Sampling-based methods. LLMs are known to suffer from instability during inference, which can lead to unfaithfulness in the generated reasoning steps. To address this issue, some work proposes to sample multiple reasoning paths instead of using greedy decoding. As a representative solution, self-consistency [429] first generates several reasoning paths and then takes an ensemble over the corresponding answers, selecting the most consistent one through majority voting. However, such a method can still lead to wrong answers when most of the reasoning paths are misled. Considering this, the authors in [426] only vote on the k most complex reasoning paths based on their observation that reasoning paths with higher complexity (e.g., more reasoning steps) usually have better performance. Furthermore, MCR [512] proposes referring to the steps from other reasoning paths when generating the next step, and performs reasoning across multiple reasoning paths to generate the final answer.

• Verification-based methods. The sequential nature of reasoning steps in CoTs can lead to the accumulation of errors in the generated CoTs when certain steps are incorrect. To mitigate this problem, recent studies propose to verify the correctness of generated reasoning steps with either trained verifiers or LLMs themselves. For example, DIVERSE [511] trains solution-level and step-level verifiers respectively to

[p. 53]

Verification-based CoT
based CoTSampling-
CoT
ToT
GoT
Input
... Input
Input
Input
Input
Verification
✖     ...     ✖
Ensemble
Output
Output
Output
Output
Output
Reason        Backtrack        Aggregate        Unevaluated thought        Positive thought        Negative thought

Fig. 15: An illustration of the evolution of CoT prompting strategies. It begins with the basic CoT approach and progresses to enhanced CoT generation techniques, including sampling-based and verification-based methods. Finally, it extends to variations of the chain structure, such as trees and graphs. Here, “thought” refers to an intermediate reasoning step as stated in [33, 444].

examine the reasoning steps at different granularities. Another approach [513] utilizes LLMs to verify the correctness of reasoning steps through step-by-step self-verification with a specially designed reasoning format. In addition, several studies propose backward reasoning for verification: it first deduces the necessary question conditions [514, 515] or variables [516] from the model’s predictions, and then compares them with the original ones.

**Reasoning Structure Extension.** Despite the generality, the chain reasoning structure of basic CoT prompting limits its effectiveness in solving complex tasks, which require exploration like foresight and backtracking during inference. Therefore, many studies have been devoted to extending the reasoning structure by designing more intricate thought processes, e.g., tree- and graph-structured reasoning.

• Tree-structured reasoning. This approach (exemplified by Tree of Thoughts (ToT) [444, 517]) formulates the reasoning process in a hierarchical tree structure, where intermediate thoughts are nodes. In this way, it enables LLMs to explore multiple reasoning paths in parallel and further supports the operation of lookahead and backtracking to facilitate more comprehensive decisions. In addition, TouT [518] takes the uncertainty of intermediate thoughts into account for thought evaluation based on Monte Carlo Dropout.

## Links

- Topic: [Chain-of-thought (CoT) prompting](/topics/chain-of-thought-prompting.md)
- Continues in: [6.3.2 Improved CoT Prompting Strategies (part 2)](/papers/llm-survey/6-3-2-improved-cot-prompting-strategies-part-2.md)
- Parent section: [6.3 Chain-of-Thought Prompting](/papers/llm-survey/6-3-chain-of-thought-prompting.md)
- Previous section: [6.3.1 Basic CoT Prompting Approach](/papers/llm-survey/6-3-1-basic-cot-prompting-approach.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
