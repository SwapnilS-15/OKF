---
type: Paper Section
title: "8.1.1 LLM for Classic NLP Tasks (part 2 of 2)"
description: "LLM Survey, 8 APPLICATIONS › 8.1 LLM for Research Community › 8.1.1 LLM for Classic NLP Tasks (part 2 of 2), p. 71."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["8 APPLICATIONS", "8.1 LLM for Research Community", "8.1.1 LLM for Classic NLP Tasks"]
pages: [71, 71]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=71"
    title: "A Survey of Large Language Models, p. 71"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 8.1.1 LLM for Classic NLP Tasks (part 2 of 2)

*A Survey of Large Language Models › 8 APPLICATIONS › 8.1 LLM for Research Community › 8.1.1 LLM for Classic NLP Tasks · p. 71*

[p. 71]

• Word/Sentence-level Tasks
• Sequence Tagging
LLM for Classic NLP Tasks
• Information Extraction
• Text Generation
Classic Scenarios
• LLM as IR Model
LLM for IR
• LLM-Enhanced IR Models
• LLM as Recommendation Model
• LLM-enhanced Recommendation Models
LLM for Recommendation
• LLM as Recommendation Simulator
Research
Directions
• Vision-Language Alignment Pre-Training
Multimodal LLMs
• Visual Instruction Tuning
• Evaluation of MLLM
Enhanced Capabilities
• Retrieval-augmented LLM
KG Enhanced LLM
• Synergy Augmented LLM
LLM for
• Components: Memory/Planning/Execution
LLM-based Agent
Application
• Single/Multi-agent based Application
New Scenarios
• Score/Language-based Evaluation
LLM for Evaluation
• Instruction Design, Multiple Feedbacks, Debate Agent
• Meta-Evaluation
Specific Domains        Scientific
Healthcare     Finance      Research      Law     Education

Fig. 18: The applications of LLMs in representative research directions and downstream domains.

success, recent work also reveals that LLMs are hard to well address the generation tasks about low-resource languages and domains, e.g., Marathi-to-English translation [772], due to their unbalanced training data across different languages.

**Summary**. Based on the above discussion, we summarize the suggestions, and future direction about the use of LLMs in classic NLP tasks as follows:

• Suggestions: LLMs and small models have their own merits in different aspects: LLMs are can provide unified solutions to various NLP tasks and achieve competitive performance (especially in the zero/few-shot setting), while small models are economical to develop and can be specially tuned according to target tasks, which can achieve good performance with sufficient high-quality labeled data [755, 756, 773, 774]. In applications, one can make suitable choices based on the actual needs, comprehensively considering flexibility, data availability, training compute, and efficiency.

• Future direction: Despite the excellent general capacities, LLMs still cannot effectively process the NLP tasks in low-resource domains, e.g., minor language translation. To tackle such tasks, it needs to develop effective approaches to injecting necessary task information or domainspecific knowledge into LLMs, either through fine-tuning or prompting. In addition, it is still challenging for LLMs to handle complex semantic relations in classic NLP tasks (e.g., nested entity extraction), which is worth more exploration from the underlying working mechanism of LLMs. It is also promising to combine LLMs and fine-tuned small language models for complementing with each other in solving complex cases of classic NLP tasks [775]. Another promising direction is to conduct human-machine collaborative research (e.g., conversational translation [771]) on NLP tasks, since LLMs can effectively understand human instructions and make meaningful responses.

## Links

- Previous part: [8.1.1 LLM for Classic NLP Tasks (part 1)](/papers/llm-survey/8-1-1-llm-for-classic-nlp-tasks-part-1.md)
- Next section: [8.1.2 LLM for Information Retrieval](/papers/llm-survey/8-1-2-llm-for-information-retrieval-part-1.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
