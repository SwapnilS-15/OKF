---
type: Paper Section
title: "8.1.3 LLM for Recommender Systems (part 1 of 2)"
description: "LLM Survey, 8 APPLICATIONS › 8.1 LLM for Research Community › 8.1.3 LLM for Recommender Systems (part 1 of 2), pp. 72–73."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["8 APPLICATIONS", "8.1 LLM for Research Community", "8.1.3 LLM for Recommender Systems"]
pages: [72, 73]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=72"
    title: "A Survey of Large Language Models, pp. 72–73"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 8.1.3 LLM for Recommender Systems (part 1 of 2)

*A Survey of Large Language Models › 8 APPLICATIONS › 8.1 LLM for Research Community › 8.1.3 LLM for Recommender Systems · pp. 72–73*

[p. 72]

Unlike IR systems that analyze user search queries to retrieve relevant documents, recommender systems (RS) aim to capture the underlying user preference and provide appropriate information resources to users [801–804]. Typically, existing studies train a recommendation model (either classic or deep learning model) by fitting it over the user’s logged data (e.g., click data) [747, 805]. However, these models often suffer from a series of technical issues, e.g., cold-start recommendation, domain transfer, and poor explainability. Recently, LLMs have demonstrated the potential to alleviate these issues of recommendation models [355, 806, 807], due to the strong capacities of domain generalization and language generation. In this part, we briefly review the recent progress of LLMs in recommender systems, from the following three aspects, namely LLMs as recommendation models, LLM-enhanced recommendation models, and LLMs as recommendation simulators.

**LLMs as Recommendation Models.** With specific methods or mechanisms, LLMs can be adapted to serve as recommendation models. Existing work along this line can be generally divided into two main categories. First, some methods prompt LLMs for completing the recommendation task in a zero-shot paradigm (i.e., without parameter tuning) [808, 809]. A series of prompt engineering methods like recency-focused and in-context learning are introduced to improve recommendation performance as well as alleviate the potential model biases [810, 811]. Second, another category of studies aim to specialize LLMs for personalized recommendation through instruction tuning [355, 812]. Specially, high-quality instruction data is key to adapt LLMs to the recommendation tasks, which can be constructed based on user-item interactions with heuristic templates. To further improve the instruction diversity, InstructRec [355] employs self-instruct technique to simulate large amounts of potential user instructions in various scenarios like product search and personalized recommendations. In addition to representing each item by its text description, there is also growing attention on extending LLM’s vocabulary with semantic identifiers in recommender systems [813, 814], to incorporate collaborative semantics into LLMs.

**LLM-enhanced Recommendation Models.** In addition to instructing LLMs to directly provide recommendations, researchers also propose leveraging the universal knowledge encoded in LLMs to improve traditional recommender systems. Existing approaches in this line can be divided into three main categories. The first category employs LLMs to infer users’ potential intention from their historical interaction data. Furthermore, traditional recommendation/search models employ the inferred intentions to improve the retrieval of relevant items [815, 816]. Additionally, several studies explore the use of LLMs as feature encoders. They employ LLMs to encode the side information of items and users (e.g., item’s descriptions and user’s reviews), thus deriving more informative representations of users and items.

[p. 73]

These representations are then fed into traditional recommender systems as augmented input [817, 818]. As another alternative approach, several studies [819, 820] adopt a distillation-like way to transfer LLM’s capacities (e.g., semantic encoding) to improve traditional recommenders (i.e., small models). Specially, they align the hidden states of LLMs and traditional recommendation models via joint training. After training, since only the enhanced small model will be deployed online, it can avoid the huge overhead of LLMs in online service.

**LLM as Recommendation Simulator.** Inspired by the recent success of autonomous AI agents [821], LLMs have been also utilized to develop recommendation simulators [822, 823] (exemplified by RecAgent [822]), showing great potential to simulate user real behaviors in recommender systems [822, 824, 825]. Specifically, to make personalized simulation, an agent will be equipped with a profiling module that encompasses relevant identity information. Then, a memory module is introduced to store agents’ past interaction experiences. During the process of simulation, agents are further prompted to conduct self-reflection based on their past experiences, to capture their underlying user preference. Most of existing recommendation simulators are conducted in a user-oriented way, without explicitly modeling the items in the interaction process. To address this, AgentCF [824] models both users and items as agents, and further facilitates collaborative reflections to simulate useritem interactions, so as to capturing the two-sided relations between users and items.

## Links

- Continues in: [8.1.3 LLM for Recommender Systems (part 2)](/papers/llm-survey/8-1-3-llm-for-recommender-systems-part-2.md)
- Parent section: [8.1 LLM for Research Community](/papers/llm-survey/8-1-llm-for-research-community.md)
- Previous section: [8.1.2 LLM for Information Retrieval](/papers/llm-survey/8-1-2-llm-for-information-retrieval-part-2.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
