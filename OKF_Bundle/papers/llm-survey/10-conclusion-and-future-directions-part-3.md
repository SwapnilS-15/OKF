---
type: Paper Section
title: "10 CONCLUSION AND FUTURE DIRECTIONS (part 3 of 5)"
description: "LLM Survey, 10 CONCLUSION AND FUTURE DIRECTIONS (part 3 of 5), pp. 97–98."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["10 CONCLUSION AND FUTURE DIRECTIONS"]
pages: [97, 98]
part: [3, 5]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=97"
    title: "A Survey of Large Language Models, pp. 97–98"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 10 CONCLUSION AND FUTURE DIRECTIONS (part 3 of 5)

*A Survey of Large Language Models › 10 CONCLUSION AND FUTURE DIRECTIONS · pp. 97–98*

[p. 97]

**Safety and Alignment.** Despite the capacities, LLMs are faced with great safety challenges in practical use. As a fundamental issue of probabilistic modeling nature, LLMs exhibit a tendency to generate hallucinations [640], referring to texts that seem plausible but may be factually incorrect [46]. What is worse, LLMs might be elicited by intentional instructions to produce harmful, biased, or toxic texts for malicious systems, leading to the potential risks of misuse [55, 66]. To have a detailed discussion of the safety issues of LLMs (e.g., privacy, overreliance, disinformation, and influence operations), the readers can refer to the GPT-3/4 technical reports [46, 55]. As the major technical approach to averting these issues, alignment methods (e.g., RLHF) [66, 116] have been widely used by leveraging human feedback for developing well-aligned LLMs. However, RLHF heavily relies on high-quality human feedback data from professional labelers, which is costly and timeconsuming to recruit qualified human annotators. Therefore, it is necessary to improve the RLHF framework for reducing the efforts of human labelers and seek a more efficient annotation approach with guaranteed data quality, e.g., LLMs can be employed to assist the labeling work. Furthermore, it is also suggested to develop simplified optimization algorithms for alignment [388, 391], to reduce the training difficulty and unstability of RLHF. As another practical approach, red teaming [132, 367] has been adopted for improving the model safety of LLMs, which utilizes the collected adversarial prompts to refine the LLMs (i.e., avoiding the attacks from red teaming). In addition, privacy concerns are also important to consider when fine-tuning LLMs with domain-specific data, and thus federated based learning [1081] can be useful in privacy-restricted scenarios.

**Application and Ecosystem.** As LLMs have shown strong capacities in solving various tasks, they can be applied in a broad range of real-world applications (i.e., following task-specific natural language instructions). As a remarkable progress, ChatGPT has potentially changed the way how humans access information, which has been additionally integrated in the release of New Bing. Generally, in the near future, it can be foreseen that LLMs would have a significant impact on information-seeking techniques, including both search engines and recommender systems. Furthermore, LLMs make it possible to develop more intelligent systems (e.g., autonomous AI agents) to tackle various complex tasks in real-world scenarios. Specially, Assistants API has been launched by OpenAI (featured by instructions, knowledge and tool use), enabling rapid development of agent-like assistants within the applications. This wave of technical innovation would lead to an ecosystem of LLM-empowered applications (e.g., OpenAI’s GPT Store), which has a close connection with human life. Lastly, the rise of

[p. 98]

LLMs sheds light on the exploration of artificial general intelligence (AGI). It is promising to develop more smart AI systems than ever. However, in this development process, AI safety should be one of the primary concerns, i.e., making AI lead to good for humanity but not bad [40].

CODA

It is not an easy job to write this long survey and update its content with timely work. First of all, we would like to sincerely thank the support from the readers and our team members. We work very hard on this survey, and hope that it can present a comprehensive, timely reference for LLMs.

**Survey Writing**. This survey was planned during a discussion meeting held by our research team, and we aimed to summarize the recent advances of large language models as a highly readable report for our team members. The first draft was finished on March 13, 2023, in which our team members tried their best to include the related studies about LLMs in a relatively objective, comprehensive way. Then, we have extensively revised the writing and contents in several passes. Due to the space limit, we can only include a fraction of existing LLMs in Figure 3 and Table 1, by setting the selection criterion. However, we set a more relaxed criterion for model selection on our GitHub page ([https://github.com/RUCAIBox/LLMSurvey](https://github.com/RUCAIBox/LLMSurvey)), which will be regularly maintained. We release the initial version on March 31, 2023, the major revision on June 29, 2023, and second version on September 10, 2023, and this latest version (major revision) on November 23, 2023.

## Links

- Topic: [Alignment](/topics/alignment.md)
- Topic: [Overreliance](/topics/overreliance.md)
- Topic: [Privacy and security](/topics/privacy.md)
- Previous part: [10 CONCLUSION AND FUTURE DIRECTIONS (part 2)](/papers/llm-survey/10-conclusion-and-future-directions-part-2.md)
- Continues in: [10 CONCLUSION AND FUTURE DIRECTIONS (part 4)](/papers/llm-survey/10-conclusion-and-future-directions-part-4.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
