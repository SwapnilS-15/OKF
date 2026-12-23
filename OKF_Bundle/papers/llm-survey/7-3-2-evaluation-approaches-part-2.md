---
type: Paper Section
title: "7.3.2 Evaluation Approaches (part 2 of 5)"
description: "LLM Survey, 7 CAPACITY AND EVALUATION › 7.3 Benchmarks and Evaluation Approaches › 7.3.2 Evaluation Approaches (part 2 of 5), p. 64."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["7 CAPACITY AND EVALUATION", "7.3 Benchmarks and Evaluation Approaches", "7.3.2 Evaluation Approaches"]
pages: [64, 64]
part: [2, 5]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=64"
    title: "A Survey of Large Language Models, p. 64"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 7.3.2 Evaluation Approaches (part 2 of 5)

*A Survey of Large Language Models › 7 CAPACITY AND EVALUATION › 7.3 Benchmarks and Evaluation Approaches › 7.3.2 Evaluation Approaches · p. 64*

[p. 64]

```
 Method              Evaluation                   Model Types              Abilities/Domain              Data Source
                    MMLU [362]             Base/Fine-tuned/Specialized          General              Human exam/practice
                    BIG-bench [70]         Base/Fine-tuned/Specialized          General               Human annotation
                     HELM [522]            Base/Fine-tuned/Specialized          General              Benchmark collection
             Open LLM Leaderboard [709]    Base/Fine-tuned/Specialized          General              Benchmark collection
                    AGIEval [710]          Base/Fine-tuned/Specialized          General              Human exam/practice
                    MMCU [711]             Base/Fine-tuned/Specialized          General              Human exam/practice
                     M3KE [712]            Base/Fine-tuned/Specialized          General              Human exam/practice
                     C-Eval [713]          Base/Fine-tuned/Specialized          General              Human exam/practice
                     Xiezhi [714]          Base/Fine-tuned/Specialized          General              Human exam/practice
                 OpenCompass [715]         Base/Fine-tuned/Specialized          General              Benchmark collection
             Chain-of-Thought Hub [716]         Base/Fine-tuned                 General              Benchmark collection
                     KoLA [717]                 Base/Fine-tuned          Knowledge utilization               Web
                      ARB [718]                    Fine-tuned              Complex reasoning         Human exam/practice
Benchmark          APIBench [719]               Base/Fine-tuned            Tool manipulation                 Web
                    APIBank [720]                  Fine-tuned              Tool manipulation               Synthesis
                   ToolAlpaca [721]             Base/Fine-tuned            Tool manipulation               Synthesis
                    T-Bench [722]                  Fine-tuned              Tool manipulation               Synthesis
                   ToolBench [723]                 Fine-tuned              Tool manipulation               Synthesis
                    BOLAA [724]                 Base/Fine-tuned         Environment interaction      Benchmark collection
                  AgentBench [725]              Base/Fine-tuned         Environment interaction  Human annotation/Synthesis
                    HaluEval [604]              Base/Fine-tuned            Human alignment       Human annotation/Synthesis
                  PromptBench [726]             Base/Fine-tuned               Robustness             Benchmark collection
                  HumanEval [105]          Base/Fine-tuned/Specialized       Code synthesis           Human annotation
                  MultiMedQA [354]                 Specialized                 Healthcare            Benchmark collection
                     FLUE [727]                    Specialized                  Finance              Benchmark collection
                   LegalBench [728]                Specialized                   Legal                Human annotation
 Human           Chatbot Arena [729]       Base/Fine-tuned/Specialized     Human Alignment            Human annotation
                    SciBench [730]                 Fine-tuned              Complex reasoning         Human exam/practice
                   AlpacaEval [731]                Fine-tuned             Instruction following            Synthesis
                   MT-bench [729]                  Fine-tuned              Human alignment            Human annotation
  Model            TrustGPT [732]               Base/Fine-tuned            Human alignment           Benchmark collection
                  LMExamQA [733]                Base/Fine-tuned          Knowledge utilization             Synthesis
                    ChatEval [734]              Base/Fine-tuned          Knowledge utilization       Benchmark collection
```

and tested abilities. Next, we will discuss the evaluation approaches for different types of LLMs.

**Evaluation of Base LLMs.** Base LLMs refer to the model checkpoints obtained right after pre-training. For base LLMs, we mainly focus on examining the basic abilities (Section 7.1), such as complex reasoning and knowledge utilization. Since most of these basic abilities can be assessed with well-defined tasks, benchmark-based approaches have been widely used to evaluate base LLMs. Next, we will introduce common evaluation benchmarks and evaluation procedures for base LLMs.

## Links

- Previous part: [7.3.2 Evaluation Approaches (part 1)](/papers/llm-survey/7-3-2-evaluation-approaches-part-1.md)
- Continues in: [7.3.2 Evaluation Approaches (part 3)](/papers/llm-survey/7-3-2-evaluation-approaches-part-3.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
