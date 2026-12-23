---
type: Method
title: Tool use and LLM agents
description: LLMs calling external tools (search engines, calculators, code interpreters, APIs, plugins) to cover their weaknesses, and LLM-based agents built from memory, planning and execution components.
tags: [method, tools, agents, llm, interaction]
aliases: [tool manipulation, tool learning, plugins, LLM agents, LLM-empowered agent, autonomous agents, function calling, external tools]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/llm-survey/2-1-background-for-llms-part-4.md"
    title: "A Survey of Large Language Models: 2.1 Background for LLMs (part 4 of 5) (pp. 6–7)"
  - id: s2
    resource: "/papers/llm-survey/7-2-3-tool-manipulation.md"
    title: "A Survey of Large Language Models: 7.2.3 Tool Manipulation (pp. 62–63)"
  - id: s3
    resource: "/papers/llm-survey/9-2-1-overall-framework.md"
    title: "A Survey of Large Language Models: 9.2.1 Overall Framework. (p. 80)"
  - id: s4
    resource: "/papers/llm-survey/9-2-2-applications.md"
    title: "A Survey of Large Language Models: 9.2.2 Applications (pp. 80–81)"
  - id: s5
    resource: "/papers/llm-survey/9-2-3-discussion.md"
    title: "A Survey of Large Language Models: 9.2.3 Discussion (p. 81)"
  - id: s6
    resource: "/papers/llm-survey/6-4-1-the-overall-framework.md"
    title: "A Survey of Large Language Models: 6.4.1 The Overall Framework (p. 54)"
  - id: s7
    resource: "/papers/llm-survey/7-2-2-interaction-with-external-environment.md"
    title: "A Survey of Large Language Models: 7.2.2 Interaction with External Environment (p. 62)"
  - id: s8
    resource: "/papers/sparks-of-agi/5-1-2-discussion.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 5.1.2 Discussion (p. 49)"
  - id: s9
    resource: "/papers/sparks-of-agi/5-1-1-using-multiple-tools-to-solve-more-complex-tasks-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 5.1.1 Using multiple tools to solve more complex tasks (part 1 of 4) (pp. 44–45)"
  - id: s10
    resource: "/papers/sparks-of-agi/5-2-embodied-interaction.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 5.2 Embodied Interaction (p. 49)"
  - id: s11
    resource: "/papers/sparks-of-agi/10-2-on-the-path-to-more-general-artificial-intelligenc-part-2.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 10.2 On the path to more general artificial intelligence (part 2 of 2) (p. 94)"
  - id: s12
    resource: "/papers/gpt-4-technical-report/system-card/2-10-interactions-with-other-systems-part-1.md"
    title: "GPT-4 Technical Report: 2.10 Interactions with other systems (part 1 of 2) (p. 56)"
  - id: s13
    resource: "/papers/gpt-4-technical-report/system-card/2-9-potential-for-risky-emergent-behaviors.md"
    title: "GPT-4 Technical Report: 2.9 Potential for Risky Emergent Behaviors (pp. 54–56)"
  - id: s14
    resource: "/papers/foundation-models/2-5-interaction.md"
    title: "On the Opportunities and Risks of Foundation Models: 2.5 Interaction (p. 44)"
---

# Tool use and LLM agents

## Summary

LLMs are trained as text generators. They are weak at tasks not well expressed in text (e.g. numerical computation) and limited to their training data (no up-to-date information). **Tool manipulation** fixes this with external tools such as calculators and search engines ([2.1 Key techniques](/papers/llm-survey/2-1-background-for-llms-part-4.md), p. 7). [Sparks of AGI](/papers/sparks-of-agi/overview.md) shows GPT-4 choosing and using tools with no special training. The [LLM survey](/papers/llm-survey/overview.md) builds on this to describe full **LLM-based agents**.

## What the papers say

### A Survey of Large Language Models
- **Tool manipulation:** tools wrapped as API calls (search engine, calculator, compiler). ChatGPT plugins, e.g. a web browser, add capabilities. Tool use is evaluated on reasoning (GSM8K, SVAMP) and knowledge QA (TruthfulQA). It is taught through in-context exemplars or fine-tuning on simulated data. LLMs can even make their own tools ([7.2.3 Tool Manipulation](/papers/llm-survey/7-2-3-tool-manipulation.md), pp. 62–63).
- **Agents:** three main components ([9.2.1 Overall Framework](/papers/llm-survey/9-2-1-overall-framework.md), p. 80):
  - **memory:** short-term = the context window; long-term = an external store with read/write;
  - **planning;**
  - **execution.**
  Workflow: perceive → write to short-term memory → process (with retrieval from long-term memory) → plan → execute. Applications and open issues are in [9.2.2](/papers/llm-survey/9-2-2-applications.md) and [9.2.3](/papers/llm-survey/9-2-3-discussion.md) (pp. 80–81).
- Planning frameworks for LLMs (plan generation, feedback, refinement) are in [6.4](/papers/llm-survey/6-4-1-the-overall-framework.md) (pp. 54–55). Interaction with external environments is in [7.2.2](/papers/llm-survey/7-2-2-interaction-with-external-environment.md) (p. 62).

### Sparks of AGI
- GPT-4 can "identify and use external tools on its own in order to improve its performance". It reasons about which tools it needs, parses their output and reacts appropriately, "all without any specialized training or fine-tuning" ([5.1.2 Discussion](/papers/sparks-of-agi/5-1-2-discussion.md), p. 49). Multi-tool examples are in [5.1.1](/papers/sparks-of-agi/5-1-1-using-multiple-tools-to-solve-more-complex-tasks-part-1.md) (pp. 44–49).
- **Limitations:** it still needs a prompt saying tools are allowed. It doesn't always know when to use a tool, e.g. it searched for the capital of France. It also made repeated errors, though it could fix them after feedback from the environment ([5.1.2](/papers/sparks-of-agi/5-1-2-discussion.md), p. 49).
- **Embodied interaction:** text-based games and real-world problems through a natural-language interface ([5.2 Embodied Interaction](/papers/sparks-of-agi/5-2-embodied-interaction.md), p. 49).
- External tool calls (calculator, database search, code execution) are one proposed direction towards more general intelligence ([10.2](/papers/sparks-of-agi/10-2-on-the-path-to-more-general-artificial-intelligenc-part-2.md), p. 94).

### GPT-4 System Card
- Red teamers tested GPT-4 chained with other tools on potentially adversarial tasks, e.g. finding purchasable alternatives to chemical compounds ([2.10 Interactions with other systems](/papers/gpt-4-technical-report/system-card/2-10-interactions-with-other-systems-part-1.md), p. 56). ARC tested agent-like autonomous replication ([2.9](/papers/gpt-4-technical-report/system-card/2-9-potential-for-risky-emergent-behaviors.md), p. 55).

### Foundation Models report
- Covers how foundation models change interaction for developers and end users ([2.5 Interaction](/papers/foundation-models/2-5-interaction.md), p. 44).

## Related topics
- [Retrieval-augmented generation](/topics/retrieval-augmented-generation.md)
- [Planning limitations of autoregressive models](/topics/planning-limitations-of-autoregressive-models.md)
- [Emergent abilities](/topics/emergent-abilities.md) (risky agentic behaviour)
