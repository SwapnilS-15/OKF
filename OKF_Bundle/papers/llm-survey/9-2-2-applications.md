---
type: Paper Section
title: "9.2.2 Applications"
description: "LLM Survey, 9 ADVANCED TOPICS › 9.2 LLM-empowered Agent › 9.2.2 Applications, pp. 80–81."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["9 ADVANCED TOPICS", "9.2 LLM-empowered Agent", "9.2.2 Applications"]
pages: [80, 81]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=80"
    title: "A Survey of Large Language Models, pp. 80–81"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 9.2.2 Applications

*A Survey of Large Language Models › 9 ADVANCED TOPICS › 9.2 LLM-empowered Agent › 9.2.2 Applications · pp. 80–81*

[p. 80]

Recently, LLM-based agents have shown great potential in autonomously solving complex tasks, making it feasible to rapidly develop capable applications for specific domains or tasks. In this section, we will discuss the applications in single-agent and multi-agent scenarios.

**Single-agent based Applications.** Applications based on a single-agent mode mainly aim to develop capable task solvers that can autonomously complete user requests. A large number of single-agent projects have been developed, which focus on general-purpose task solving. As a representative project, AutoGPT [536] empowers LLMs with long/short-term memory management and external tools like search engines. In order to autonomously address a user request, AutoGPT understands the request with knowledge from its memory and actions like reasoning, decomposes it into a detailed plan, executes the plan step-by-step with the assistance of tools, and refines the rest plan based on feedback from the environment. Such an iterative process continues until the user request is successfully resolved. Other similar projects include GPT-Engineer [964] and XAgent [965]. In addition, there is also some work that aims to develop autonomous agents for specific domains, such as WebGPT [81] for the web-browsing environment, ProgPrompt [532] for the real-life environment, and Voyager [699] for the Minecraft environment.

**Multi-agent based Applications.** Different from singleagent systems where agents work independently, multi-agent systems work in collaboration to unleash collective intelligence. Typically, multiple agents can be instantiated from the same or different LLMs, each with their respective roles and functions. According to the coordinating strategies among these agents, multi-agent systems can be divided into two categories: cooperation-based and competitionbased. In the cooperation-based mode, to share information and seek collaborative actions among agents, various communication protocols have been proposed, including free-form dialogue [966], structured document [967], and data embedding [968]. Based on the communication protocol, agents can be effectively organized for downstream applications, such as software engineering [967], user behavior analysis [822, 824], and society simulation [535]. As a representative project, LangChain is a framework for developing multi-agent based applications powered by LLMs. It enables users to deploy different roles of LLM-based agents and utilize them to solve tasks via working in collaboration. In addition, other similar frameworks, such

45. Section 6.4 introduces planning as a utilization approach for

46. https://www.langchain.com/

[p. 81]

as AgentVerse [969] and AutoGen [970], can also be utilized for developing multi-agent collaborative systems. In the competition-based mode, debate serves as one of the popular communication protocols to foster divergent thinking and elicit valuable external feedback among agents. Such a way is beneficial for domains that demand precise decisionmaking and accurate responses, such as mathematical reasoning [971] and evaluation [734].

## Links

- Topic: [Tool use and LLM agents](/topics/tool-use.md)
- Parent section: [9.2 LLM-empowered Agent](/papers/llm-survey/9-2-llm-empowered-agent.md)
- Previous section: [9.2.1 Overall Framework.](/papers/llm-survey/9-2-1-overall-framework.md)
- Next section: [9.2.3 Discussion](/papers/llm-survey/9-2-3-discussion.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
