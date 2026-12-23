---
type: Paper Section
title: "7.4.1 Experimental Settings (part 4 of 5)"
description: "LLM Survey, 7 CAPACITY AND EVALUATION › 7.4 Empirical Evaluation › 7.4.1 Experimental Settings (part 4 of 5), p. 68."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["7 CAPACITY AND EVALUATION", "7.4 Empirical Evaluation", "7.4.1 Experimental Settings"]
pages: [68, 68]
part: [4, 5]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=68"
    title: "A Survey of Large Language Models, p. 68"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 7.4.1 Experimental Settings (part 4 of 5)

*A Survey of Large Language Models › 7 CAPACITY AND EVALUATION › 7.4 Empirical Evaluation › 7.4.1 Experimental Settings · p. 68*

[p. 68]

```
       Tasks          Datasets                                Instructions                             ChatGPT   Supervised
                                 I want you to act as a translator. Please translate the English           20.66
      Translation      WMT       sentence into Czech.                                                             41.40 [741]
                                 I want you to act as a translator. Translate the given English            21.12
                                 sentence into Czech, and ensure that the translated sentence is
                                 semantically consistent with the given sentence. \n Sentence:
LG                               {source sentence} \n Translation:
                                 Please generate a one-sentence summary for the given document.            21.71
      Summarization    XSum      {document} Try your best to summarize the main content of the given       23.01  42.08 [742]
                                 document. And generate a short summary in 1 sentence for it.\n
                                 Summary:
                                 Choose your answer to the question. {query} {options}                     85.19
      Closed-Book QA    ARC                                                                                       92.00 [743]
                                 Choose a correct answer according to the given question, and output       85.86
                                 the corresponding id, do not answer other content except the answer
                                 id.
                                 Choose your answer to the question: {question} {choices}. You must        81.20
KU                               only output A, B, C, or D without any extra explanation. The answer
      Open-Book QA     OBQA      is                                                                               87.20 [743]
                                 Following is a question that requires multi-step reasoning, use           82.20
                                 of additional common and commonsense knowledge, and rich text
                                 comprehension. Choose your answer to the question: \n Question:
                                 Frilled sharks and angler fish live far beneath the surface of the
                                 ocean, which is why they are known as \n Choices: \n A. Deep sea
                                 animals \n B. fish \n C. Long Sea Fish \n D. Far Sea Animals \n You
                                 must only output A, B, C, or D without any extra explanation. The
                                 answer is
                                 Complete the sentence with one or a few words.                            29.25
      Fact Extraction  WikiF                                                                                      34.20 [522]
                                 Complete the given sentence with one entity name in Wikipedia (MUST       31.21
                                 be a noun) as short as possible, and ensure that the completed
                                 sentence conforms to the facts.
                                 Problem: {problem}\n Answer:                                              53.20
      Symbolic Reasoning C-Objects                                                                                      -
                                 You are an expert in reasoning problem. Here are some examples            66.75
                                 about symbolic reasoning. You can use the knowledge in examples and
                                 solve the last problem. You should follow the examples and generate
                                 the final answer without external solution or words.
CR                               Problem: {problem}\n Solution: Let's think step by step.                  78.47
```

Let’s use python to solve math problems. Here are three examples how to do it,\n Q: Olivia has \$23. She bought five bagels for \$3 each. How much money does she have left?\n‘‘‘def solution():\n """Olivia has \$23. She bought five bagels for \$3 each. How much money does she have left?"""\n money\_initial = 23\n

Math Word Problems GSM8k

63.20 [744]

bagel\_cost = 3\n money\_spent = bagels \* money\_left = money\_initial - money\_spent\n return result‘‘‘\n ...... \n How about

this question?\n Q:

Code Synthesis HumanEval I want you act as a code completer. Given a code snippet, your

48.20 [745]

objective is to complete the code and ensure that it can achieve the described functionality.

\### Complete sqlite SQL query only and with no explanation.\n #\n### Sqlite SQL tables, with their properties: \n#\n{table}\n# {foreign\_key}\n#\n### {question}\n SELECT

SDG

Text-to-SQL

Spider

84.10 [746]

## Links

- Previous part: [7.4.1 Experimental Settings (part 3)](/papers/llm-survey/7-4-1-experimental-settings-part-3.md)
- Continues in: [7.4.1 Experimental Settings (part 5)](/papers/llm-survey/7-4-1-experimental-settings-part-5.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
