---
type: Paper Section
title: "7.1.3 Complex Reasoning (part 2 of 3)"
description: "LLM Survey, 7 CAPACITY AND EVALUATION › 7.1 Basic Ability › 7.1.3 Complex Reasoning (part 2 of 3), pp. 60–61."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["7 CAPACITY AND EVALUATION", "7.1 Basic Ability", "7.1.3 Complex Reasoning"]
pages: [60, 61]
part: [2, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=60"
    title: "A Survey of Large Language Models, pp. 60–61"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 7.1.3 Complex Reasoning (part 2 of 3)

*A Survey of Large Language Models › 7 CAPACITY AND EVALUATION › 7.1 Basic Ability › 7.1.3 Complex Reasoning · pp. 60–61*

[p. 60]

cially designed for evaluating LLMs. We do not consider symbolic reasoning methods in traditional NLP tasks, such as deducing logical rules from the knowledge graphs in KBQA.

39. Following [33], we mainly discuss symbolic reasoning tasks spe-

[p. 61]

ally pre-training LLMs on large-scale mathematical corpora can largely boost their performance on mathematical reasoning tasks [35, 218, 680]. Further, since math problems in different languages share the same mathematical logic, researchers also propose a multilingual math word problem benchmark [526] to evaluate the multilingual mathematical reasoning capacity of LLMs. As another challenging task, automated theorem proving (ATP) [600, 602, 681] requires the reasoning model to strictly follow the reasoning logic and mathematical skills. To evaluate the performance on this task, PISA [601] and miniF2F [602] are two typical ATP datasets with the proof success rate as the evaluation metric. As a typical approach, existing work on ATP utilizes LLMs to aid the search for proofs using an interactive theorem prover (ITP), such as Lean, Metamath, and Isabelle [682–684]. A major limitation of ATP research is the lack of related corpora in formal language. To tackle it, several studies utilize LLMs to convert informal statements into formal proofs for augmenting new data [685] or generate drafts and proof sketches to reduce the search space of the proofs [686].

**Major Issues.** In spite of the advancements, LLMs still have several limitations in solving complex reasoning tasks.

• Reasoning inconsistency. With improved reasoning strategies (e.g., CoT prompting), LLMs can solve some complex reasoning tasks, by performing step-by-step reasoning based on the supporting logic and evidence. Despite the effectiveness, the reasoning inconsistency issue often occurs in the decomposed reasoning process. Concretely, LLMs may generate the correct answer following an invalid reasoning path, or produce a wrong answer after a correct reasoning process [33, 435], leading to inconsistency between the derived answer and the reasoning process. To alleviate this problem, existing work has proposed to guide the whole generation process of LLMs via external tools or models [430, 444, 638], to re-check the reasoning process and final answer for correcting the potential errors [687–689] or fine-tune LLMs with process-based feedback [690, 691]. For instance, Tree of Thoughts (ToT) [444] empowers LLMs to engage in the decision-making process by concurrently exploring and self-evaluating various reasoning paths. To refine the reasoning processes, Self-Refine [687] elicits feedback from LLMs on self-generated solutions, enabling the iterative refinement of solutions based on the feedback. Moreover, several studies improve the consistency in the reasoning chain of LLMs through the integration of processbased supervision during training [690, 691]. As a promising solution, recent approaches reformulate the complex reasoning tasks into code generation tasks, where the strict execution of the generated code ensures the consistency between the reasoning process and the outcome. Also, it has been revealed that there might exist inconsistency between tasks with similar inputs, where small changes in the task description may cause the model to produce different results [49, 594]. To mitigate this problem, self-consistency [429] adopts the ensemble of multiple reasoning paths to enhance the decoding process of LLMs.

Reasoning Inconsistency

LLMs may generate the correct answer following an invalid reasoning path, or produce a wrong answer after a correct reasoning process, leading to inconsistency between the derived answer and the reasoning process. The issue can be alleviated by fine-tuning LLMs with process-level feedback, using an ensemble of diverse reasoning paths, and refining the reasoning process with self-reflection or external feedback.

## Links

- Previous part: [7.1.3 Complex Reasoning (part 1)](/papers/llm-survey/7-1-3-complex-reasoning-part-1.md)
- Continues in: [7.1.3 Complex Reasoning (part 3)](/papers/llm-survey/7-1-3-complex-reasoning-part-3.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
