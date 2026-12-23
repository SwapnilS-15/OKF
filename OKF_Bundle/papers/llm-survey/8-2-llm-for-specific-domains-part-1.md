---
type: Paper Section
title: "8.2 LLM for Specific Domains (part 1 of 2)"
description: "LLM Survey, 8 APPLICATIONS › 8.2 LLM for Specific Domains (part 1 of 2), p. 77."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["8 APPLICATIONS", "8.2 LLM for Specific Domains"]
pages: [77, 77]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=77"
    title: "A Survey of Large Language Models, p. 77"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 8.2 LLM for Specific Domains (part 1 of 2)

*A Survey of Large Language Models › 8 APPLICATIONS › 8.2 LLM for Specific Domains · p. 77*

[p. 77]

In this part, we discuss the applications of LLMs on several representative domains, including healthcare, education, law, finance, and scientific research assistance.

**Healthcare** is a vital application field closely related to human life. Ever since the advent of ChatGPT, a number of studies have applied ChatGPT or other LLMs to the medical domain. It has been shown that LLMs are capable of handling a variety of healthcare tasks, e.g., biology information extraction [765], medical advice consultation [895], mental health analysis [896], and report simplification [897]. As the major technical approach, researchers typically design specific prompts or instructions to guide LLMs to perform a wide range of medical tasks. To further harness the power of LLMs in the healthcare domain, researchers propose to develop healthcare-related LLMs [354, 898, 899]. Specifically, the Med-PaLM models [354, 898] achieves expert-level performance on the United States Medical Licensing Examination (USMLE), and earns greater approval from physicians in answering consumer’s medical questions. However, LLMs may fabricate medical misinformation [897, 900], e.g., misinterpreting medical terms and suggesting advice inconsistent with medical guidelines. In addition, it would also raise privacy concerns to upload the health information of patients [765] into a commercial server that support the LLM.

**Education** is also an important application domain where LLMs potentially exert significant influence. Existing work has found that LLMs can achieve student-level performance on standardized tests [46] in a variety of subjects of mathematics (e.g., physics, computer science) on both multiplechoice and free-response problems. In addition, empirical studies have shown that LLMs can serve as writing or reading assistant for education [901, 902]. A recent study [902] reveals that ChatGPT is capable of generating logically

consistent answers across disciplines, balancing both depth and breadth. Another quantitative analysis [901] shows that students utilizing ChatGPT (either keeping or refining the results from LLMs as their own answers) perform better than average students in some courses from the computer security field. Recently, several perspective papers [903, 904] also explore various application scenarios of LLMs in classroom teaching, such as teacher-student collaboration, personalized learning, and assessment automation. However, the application of LLMs in education may lead to a series of practical issues, e.g., plagiarism, potential bias in AI-generated content, overreliance on LLMs, and inequitable access for non-English speaking individuals [905].

**Law** is a specialized domain that is built on professional domain knowledge. Recently, a number of studies have applied LLMs to solve various legal tasks, e.g., legal document analysis [906], legal judgment prediction [907], and legal document writing [908]. A recent study [909] has found that LLMs exhibit powerful abilities of legal interpretation and reasoning. Moreover, the latest GPT-4 model achieves a top 10% score in a simulated bar exam compared with human test-takers [46]. To further improve the performance of LLMs in the law domain, specially designed legal prompt engineering are employed to yield advanced performance in long legal document comprehension and complex legal reasoning [910, 911]. To summarize the progress, LLMs can act as helpful assistants to legal profession. Despite the progress, the use of LLMs in law raises concerns about legal challenges, including copyright issues [912], personal information leakage [913], or bias and discrimination [914].

**Finance** is an important field where LLMs have promising application prospects. LLMs have been employed on various finance related tasks, such as numerical claim detection [915], financial sentiment analysis [916], financial named entity recognition [917], and financial reasoning [918]. Despite the competitive zero-shot performance exhibited by general-purpose LLMs in the finance tasks, they still underperform domain-specific PLMs containing million-scale parameters [915]. To leverage the scaling effect of LLMs, researchers collect large-scale finance corpora for continually pre-training LLMs (e.g., BloombergGPT [358], XuanYuan 2.0 [919], and FinGPT [920]). BloombergGPT has demonstrated remarkable performance across a diverse range of financial tasks while maintaining competitive performance in general-purpose tasks [358]. Nevertheless, it is imperative to consider the potential risks in the application of LLMs in finance, as the generation of inaccurate or harmful content by LLMs could have significant adverse implications for financial markets [358]. Therefore, it needs more strict reviewing and monitoring on the use of LLMs in the financial field.

## Links

- Continues in: [8.2 LLM for Specific Domains (part 2)](/papers/llm-survey/8-2-llm-for-specific-domains-part-2.md)
- Parent section: [8 APPLICATIONS](/papers/llm-survey/8-applications.md)
- Previous section: [8.1.6 LLM for Evaluation](/papers/llm-survey/8-1-6-llm-for-evaluation-part-2.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
