---
type: Paper Section
title: "9.2.1 Overall Framework."
description: "LLM Survey, 9 ADVANCED TOPICS › 9.2 LLM-empowered Agent › 9.2.1 Overall Framework., p. 80."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["9 ADVANCED TOPICS", "9.2 LLM-empowered Agent", "9.2.1 Overall Framework."]
pages: [80, 80]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=80"
    title: "A Survey of Large Language Models, p. 80"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 9.2.1 Overall Framework.

*A Survey of Large Language Models › 9 ADVANCED TOPICS › 9.2 LLM-empowered Agent › 9.2.1 Overall Framework. · p. 80*

[p. 80]

Next, we first detail the key components of an LLM-based agent and then present the typical workflow.

**Components.** Typically, there are three main components in an LLM-based agent: memory, planning, and execution. Specifically, the memory component aims to store the information perceived from the environment and can be utilized to support decision-making. In particular, LLM-based agents usually maintain information in both shortterm memory and long-term memory with the operations of reading and writing. Short-term memory usually refers to the internal context window of LLMs (i.e., input), where LLMs can read and write through actions like reasoning [963]. While long-term memory can be mapped to the external storage like vector databases [539], where LLMs can read through retrieval and write with reflection [688]. Specially, profiles are usually implemented with long-term memory, which is an important feature for an agent that specifies its role and function [821]. The planning component is responsible for generating the action plan based on the information from the memory component. In data format, the plan usually takes the form of text-based instructions [434] or code-based programs [436]. To generate it, LLM-based agents will first propose several candidates and then select a more suitable one among them [429]. The initial plan can be further refined with execution feedback from the environment [530]. The execution component is in charge of carrying out the plan from the planning component, which can be fulfilled by the internal LLM [434] or external tools [963].

**Workflow.** With the three components mentioned above, a typical workflow of an LLM-based agent is as follows. First, it receives information from the environment and writes it into short-term memory. Then, the agent processes the newly received information in the short-term memory. Such a process can be enhanced with information retrieved from long-term memory. Subsequently, the planning component utilizes the processed information from short-term memory to generate the next plan. Finally, the execution component carries out the plan generated from the planning component, which can be further assisted with external tools. By repeating the aforementioned process, the LLM-based agent can autonomously adjust its behavior in response to feedback from the environment and ultimately achieve its goal. Once LLM-based agents receive user requests or

LLMs, while in this section, we describe its utilization as a functional component in LLM-based agents.

## Links

- Topic: [Tool use and LLM agents](/topics/tool-use.md)
- Parent section: [9.2 LLM-empowered Agent](/papers/llm-survey/9-2-llm-empowered-agent.md)
- Previous section: [9.2 LLM-empowered Agent](/papers/llm-survey/9-2-llm-empowered-agent.md)
- Next section: [9.2.2 Applications](/papers/llm-survey/9-2-2-applications.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
