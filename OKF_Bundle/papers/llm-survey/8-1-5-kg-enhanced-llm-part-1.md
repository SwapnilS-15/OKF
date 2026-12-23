---
type: Paper Section
title: "8.1.5 KG-Enhanced LLM (part 1 of 2)"
description: "LLM Survey, 8 APPLICATIONS › 8.1 LLM for Research Community › 8.1.5 KG-Enhanced LLM (part 1 of 2), pp. 75–76."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["8 APPLICATIONS", "8.1 LLM for Research Community", "8.1.5 KG-Enhanced LLM"]
pages: [75, 76]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=75"
    title: "A Survey of Large Language Models, pp. 75–76"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 8.1.5 KG-Enhanced LLM (part 1 of 2)

*A Survey of Large Language Models › 8 APPLICATIONS › 8.1 LLM for Research Community › 8.1.5 KG-Enhanced LLM · pp. 75–76*

[p. 75]

Despite the excellent capacities, LLMs often suffer from challenges on knowledge-intensive tasks, such as the po-

tential to generate hallucinated content [604] and the lack of domain-specific knowledge [865]. As a promising solution, knowledge graphs (KGs), which store enormous knowledge in the triple format, i.e., ⟨ head entity, relation, tail entity ⟩, can be utilized to enhance the task performance of LLMs by providing precise and necessary knowledge. Generally, knowledge enhanced approaches can be expanded into other forms of structured data (e.g., tables and databases) [864], while we limit our discussion to the integration of KG for improving LLMs, which are detailed in two aspects, namely retrieval-augmented LLM and synergy-augmented LLM.

**Retrieval-Augmented LLM.** Due to the huge amount of fact records in a KG, existing work typically adopts a retrieval model to first obtain a relatively small subgraph from KG, and then leverages it to enhance LLMs by enriching the relevant knowledge. Before the advent of LLMs, the retrieved subgraphs are often supplemented into training data, injecting knowledge information into PLMs via parameter learning [866–868]. In contrast, to leverage the retrieved knowledge, LLMs mainly incorporate it as part of the prompt, without parameter update. To implement this approach, there are two main technical problems, i.e., how to retrieve relevant knowledge from KGs and how to make better use of the structured data by LLMs. For the first issue (i.e., retrieving relevant knowledge), a typical approach is to train a small language model (e.g., RoBERTa) to identify question-related fact triples [869]. To further improve the retrieval performance, several studies also propose an iterative reading-then-reasoning framework, enabling the LLM to interact with the KG multiple times and acquire the required knowledge in a more accurate way [451]. For the second issue (i.e., utilizing retrieved knowledge), a straightforward approach is to serialize the retrieved subgraph and craft specific prompts to include it as the input of LLMs [468, 653]. However, due to the loss of structured information in knowledge serialization, LLMs cannot fully capture the structural semantics conveyed by original KGs. To address this issue, several model-based approaches train a specialized language model (e.g., T5) to transform the subgraph into the natural language text [870]. To guarantee the transformation accuracy, it relies on sufficient training pairs (often unsupervised constructed) [871] and excellent model capability [872].

**Synergy-Augmented LLM.** To solve complex tasks (e.g., multi-hop question answering [658]), it often requires LLMs to query a KG multiple times, following a systematic solution plan. We call such a multi-turn interaction approach to enhancing LLM synergy-augmented LLM. To better synergize the LLM and KG in a complementary manner, recent studies propose to decompose the complex task into multiple subgoals and iteratively solve each one by leveraging the necessary knowledge from KG [451, 873, 874]. In this process, the LLM can be regarded as an autonomous agent (detailed in Section 9.2), which automatically generates the plan and executes it through interaction with the KG environment [873]. Specially, the mainstream approaches typically start by enumerating the candidates using the available knowledge information at the current step, and then retrieve the most appropriate candidates for the next step according

[p. 76]

to the question [873, 874]. By iterating the above two steps, LLMs can gradually collect relevant evidence [873, 874], and finally approach the correct solution. Despite the effectiveness, enumeration of the candidates over the KG would lead to a vast search space [875]. To address it, StructGPT [451] proposes a more efficient way to access knowledge information using the specialized interfaces for KGs. Specifically, it carefully designs the specialized interfaces according to the common data operations on KG (e.g., relation extraction and triple extraction), to ensure efficient and accurate data extraction. In this way, LLMs can be instructed to better manipulate and process the structural information of KGs, thus achieving improved task performance.

## Links

- Topic: [Retrieval-augmented generation (RAG)](/topics/retrieval-augmented-generation.md)
- Continues in: [8.1.5 KG-Enhanced LLM (part 2)](/papers/llm-survey/8-1-5-kg-enhanced-llm-part-2.md)
- Parent section: [8.1 LLM for Research Community](/papers/llm-survey/8-1-llm-for-research-community.md)
- Previous section: [8.1.4 Multimodal Large Language Model](/papers/llm-survey/8-1-4-multimodal-large-language-model-part-3.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
