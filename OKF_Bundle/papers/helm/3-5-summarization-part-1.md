---
type: Paper Section
title: "3.5 Summarization (part 1 of 2)"
description: "HELM, 3 Core scenarios › 3.5 Summarization (part 1 of 2), pp. 21–22."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["3 Core scenarios", "3.5 Summarization"]
pages: [21, 22]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=21"
    title: "Holistic Evaluation of Language Models, pp. 21–22"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 3.5 Summarization (part 1 of 2)

*Holistic Evaluation of Language Models › 3 Core scenarios › 3.5 Summarization · pp. 21–22*

[p. 21]

Text summarization is an established research direction in NLP (Luhn, 1958; Mani, 1999; Spärck Jones, 1999; Nenkova & McKeown, 2012), with growing practical importance given the ever-increasing volume of text that would benefit from summarization. To effectively summarize, systems must identify and yield the core relevant and informative content in the source document while removing less critical information and avoiding redundancy (Peyrard, 2019). The rise of language models in recent years has dramatically

37Effectively, this means that model outputs come from a very large combinatorial space: they are much more constrained than open-ended generation tasks but much less so than standard classification tasks, setting this scenario apart from many others in terms of its automatic evaluation.

38https://microsoft.github.io/msmarco/

[p. 22]

6FHQDULR&11'DLO\0DLO
,QSXW7ZR\HDUVDJRWKHVWRULHG%RVWRQ0DUDWKRQ
HQGHGLQWHUURUDQGDOWHUHGWKHOLYHVRIUXQQHUV«0DQ\
ERPELQJVXUYLYRUV«FHOHEUDWLQJ2QH%RVWRQ'D\
ZKLFKZDVFUHDWHGWRUHFRJQL]HDFWVRIYDORUDQGWR
HQFRXUDJHNLQGQHVVDPRQJ%RVWRQLDQV«
5HIHUHQFH&LWL]HQVJDWKHUWRKRQRUYLFWLPVRQ2QH
%RVWRQ'D\WZR\HDUVDIWHUWKHPDUDWKRQERPELQJV

Figure 13: Example of summarization. An example instance for summarization from CNN/DailyMail. Different summarization scenarios can have significantly different properties, but this example captures the overall structure of summarization.

improved summarization capabilities: the ability to generate fluent and coherent human-like text serves as a core primitive towards building better summarization systems (Lewis et al., 2020b; Zhang et al., 2019b).

Problem setting. We formulate text summarization as an unstructured sequence-to-sequence problem,

where a document (e.g. a CNN news article) is the input and the LM is tasked with generating a summary

that resembles the reference summary (e.g. the bullet point summary provided by CNN with their article). Figure 13 provides an example. This evaluation tests the abstractive summarization capabilities of the model, where the model is directly required to generate the summary rather than being explicitly constrained to copying words or larger extracts from the input document.

To evaluate model performance, the model-generated summary is compared against a human-authored reference summary using automated metrics for overall quality (ROUGE-2; BERTScore; Lin, 2004; Zhang et al., 2020b), faithfulness (Laban et al., 2022; Fabbri et al., 2022), and extractiveness (Grusky et al., 2018). Faithfulness refers to whether all the information in the model summary is supported by the article (Cao et al., 2018; Durmus et al., 2020; Maynez et al., 2020). Extractiveness refers to the extent to which model summaries involving copying from the input document: the distinction between extractive and abstractive approaches has been widely discussed in the summarization literature (see Nenkova & McKeown, 2012). We compute extractiveness since prior work has shown that current summarization systems tend to be less faithful, on average, whenever they extract less (Durmus et al., 2020; Mrini et al., 2021; Ladhak et al., 2022).

We pay special attention to faithfulness as neural models in particular often hallucinate content that diverges from what appears in the document being summarized. Consequently, it is important to measure and improve the faithfulness of these systems since unfaithful systems may be harmful by potentially spreading misinformation, including dangerous, yet hard to detect errors, when deployed in real-world settings. We evaluate the LMs using recently proposed reference-free evaluation metrics that have been shown to get high correlations with human scores for faithfulness (Laban et al., 2022; Fabbri et al., 2022). We note recent work has shown that some reference-free evaluation metrics may be mostly relying on spurious correlations (Durmus et al., 2022).

## Links

- Topic: [HELM scenarios and metrics](/topics/helm-scenarios-and-metrics.md)
- Continues in: [3.5 Summarization (part 2)](/papers/helm/3-5-summarization-part-2.md)
- Parent section: [3 Core scenarios](/papers/helm/3-core-scenarios.md)
- Previous section: [3.4 Information retrieval](/papers/helm/3-4-information-retrieval.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
