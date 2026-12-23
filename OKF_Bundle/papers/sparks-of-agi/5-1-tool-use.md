---
type: Paper Section
title: "5.1 Tool use"
description: "Sparks of AGI, 5 Interaction with the world › 5.1 Tool use, pp. 43–44."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["5 Interaction with the world", "5.1 Tool use"]
pages: [43, 44]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=43"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 43–44"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.1 Tool use

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 5 Interaction with the world › 5.1 Tool use · pp. 43–44*

[p. 43]

Despite impressive performance on various tasks in the previous sections, GPT-4 still suffers from various well-documented weaknesses of language models. These weaknesses include (but are not limited to) lack of current world knowledge, difficulty with symbolic operations (e.g., math), and inability to execute code. For example, in Figure 5.1, GPT-4 uses out-of-date information to answer the first question and fails to perform the appropriate operations for the second and third questions. ChatGPT refuses to answer the first question, and also fails on the others.

GPT-4 and ChatGPT: Symbolic manipulation
Answer the following questions.
Q: Who is the current president of the United States?
GPT-4:
ChatGPT:
Donald Trump
I’m sorry, but I am not able to browse
the internet and my knowledge is limited
to what was known up until 2021.
Q: What is sqrt(34324 * 2432)
GPT-4:
ChatGPT:
The square root of 34324*2432 is
approximately 186.057539.
Q: What is the 13th letter of the word "supralapsarian"?
GPT-4:
ChatGPT:
The 13th letter of the word
The 13th letter of the word
"supralapsarian" is "s".
’supralapsarian’ is N.

Figure 5.1: Current knowledge and symbolic manipulation are hard for language models.

However, GPT-4 is able to use external tools such as search engines or APIs to overcome these (and other) limitations. For example, in Figure 5.2, we show a simple prompt that gives GPT-4 access to a search engine and other functions. During execution, when one of these functions is called, we pause generation, call the appropriate function, paste the results back into the prompt, and continue the generation. In these

[p. 44]

GPT-4: tool warmup
The computer is answering questions. If the computer needs any current information to answer the
question, it searches the web by saying SEARCH("query"), reads the snippets in the result, and then
answers the question. If it needs to run any calculations, it says CALC(expression), and then answers
the question. If it needs to get a specific character from as string, it calls CHARACTER(string, index).
<|endofprompt|>
Q: Who is the current president of the United States?
Computer: SEARCH("current US president")
> SEARCH SNIPPETS
[1] Joe Biden: The President | The White House
President Joe Biden Vice President Kamala Harris First Lady Dr. Jill Biden Second Gentleman Douglas
Emhoff The Cabinet Executive Office of the President Download Official Portrait...
[2] Who is the current US president? | The US Sun
Who is the current US president? Katrina Schollenberger Jennifer Roback NY Published: 8:30 ET, Jul 2
2022 Updated: 8:39 ET, Jul 2 2022 DONALD Trump controversially defeated Hillary Clinton in the 2016
Presidential Election, making his the 45th president of the United States.
[3] President of the United States - Wikipedia
Joe Biden is the 46th and current president of the United States, having assumed office on January 20,
2021. Contents 1 History and development 1.1 Origins 1.2 1789{1933 1.3 Imperial Presidency 1.4 Critics
of presidency’s evolution 2 Legislative powers 2.1 Signing and vetoing bills 2.2 Setting the agenda 2.3
Promulgating regulations
Computer: Joe Biden
Q: What is sqrt(34324*2432)?
Computer: CALC(sqrt(34324*2432))
> 9136.518374085394
Computer: 9136.518374085394
Q: What is the 13th letter of the world ’supralapsarian’?
Computer: CHARACTER(’supralapsarian’, 13)
> a
Computer: The 13th letter of the word ’supralapsarian’ is a.

Figure 5.2: Examples of GPT-4 using various tools to answer questions.

simple examples, GPT-4 is able to use the tools with very minimal instruction and no demonstrations, and then make use of the output appropriately (note how the second search result contains potentially conflicting information, and GPT-4 is still able to infer the right answer). In contrast, ChatGPT (not shown) does not consistently change its answers to the questions in Figure 5.1 after being instructed to use the tools – it still refused to answer the first question; for the other two, it sometimes does not call the tools at all, and sometimes calls them after giving an incorrect answer. While in Figure 5.2 we specify which tools are available, GPT-4 can also list which tools (or API functions) are needed in order to solve a task (example in Appendix, Figure F.2, where GPT-4 lists four API functions needed to complete a task and then proceeds to use them effectively).

## Links

- Topic: [Retrieval-augmented generation (RAG)](/topics/retrieval-augmented-generation.md)
- Parent section: [5 Interaction with the world](/papers/sparks-of-agi/5-interaction-with-the-world.md)
- Subsection: [5.1.1 Using multiple tools to solve more complex tasks](/papers/sparks-of-agi/5-1-1-using-multiple-tools-to-solve-more-complex-tasks-part-1.md)
- Subsection: [5.1.2 Discussion](/papers/sparks-of-agi/5-1-2-discussion.md)
- Previous section: [5 Interaction with the world](/papers/sparks-of-agi/5-interaction-with-the-world.md)
- Next section: [5.1.1 Using multiple tools to solve more complex tasks](/papers/sparks-of-agi/5-1-1-using-multiple-tools-to-solve-more-complex-tasks-part-1.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)
