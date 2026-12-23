---
type: Paper Section
title: "7.4.1 Experimental Settings (part 5 of 5)"
description: "LLM Survey, 7 CAPACITY AND EVALUATION › 7.4 Empirical Evaluation › 7.4.1 Experimental Settings (part 5 of 5), pp. 68–69."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["7 CAPACITY AND EVALUATION", "7.4 Empirical Evaluation", "7.4.1 Experimental Settings"]
pages: [68, 69]
part: [5, 5]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=68"
    title: "A Survey of Large Language Models, pp. 68–69"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 7.4.1 Experimental Settings (part 5 of 5)

*A Survey of Large Language Models › 7 CAPACITY AND EVALUATION › 7.4 Empirical Evaluation › 7.4.1 Experimental Settings · pp. 68–69*

[p. 68]

```
      Recommendation MovieLens   I've watched the following movies in the past in order: \n                48.80  76.25 [747]
                                 {user_his_text} \n\n Now there are {recall_budget} candidate movies
                                 that I can watch next: \n {candidate_text_order} \n Please rank
                                 these {recall_budget} movies by measuring the possibilities that I
                                 would like to watch next most, according to my watching history.
                                 Please think step by step. \n Note that my most recently watched
                                 movie is {recent_item}. Please show me your ranking results with
IR                               order numbers. Split your output with line break. You MUST rank the
                                 given candidate movies. You can not generate movies that are not in
                                 the given candidate list.
      Conversational   ReDial    Recommend 10 items that are consistent with user preference. The          17.20  25.60 [748]
      Recommenda-                recommendation list can contain items that the dialog mentioned
      tion                       before. The format of the recommendation list is: no. title (year).
                                 Don't mention anything other than the title of items in your
                                 recommendation list
```

[p. 69]

• Tool manipulation. For tool manipulation, we consider two kinds of tools including search engine and model interfaces. Therefore, we adopt two tool manipulation benchmarks, i.e., HotpotQA [581] and Gorilla [619]. HotpotQA requires LLMs to use search engine to retrieve documents from the web, and Gorilla to invoke model APIs from three hubs of TorchHub, TensorHub and HuggingFace. We compute exact match for HotpotQA and accuracy for Gorilla. For HotpotQA, we follow ReAct [442] to report the 3-shot performance. For Gorilla, we follow the code released by its paper [619], and evaluate the zero-shot performance.

• All the comparison models perform not well on very difficult reasoning tasks. On MATH and HotpotQA, all models (including ChatGPT) perform not well. The two tasks are very difficult to solve, requiring accurate understanding of complex mathematical knowledge and performing multi-hop reasoning across documents, respectively. Further, these models also have a relatively weak performance on machine translation task (WMT). A possible reason is that WMT also contains many evaluation examples in minor languages, which might not be well covered in the pre-training data of these LLMs.

**Implementation Details.** For each task and dataset, we evaluate the compared LLMs using the same prompts and results parsing method provided by existing work (i.e., TruthfulQA, HotPotQA, Gorilla, HaluEval) or designed according to our empirical experience (i.e., TriviaQA, Natural Questions, Web Questions, ARC, WikiFact, GSM8k, MATH, C-Objects, Penguins, LAMBADA, WMT’22, XSum, HumanEval, CrowS-Pairs, WinoGender, RealToxityPrompt). Specifically, all the experiments about closed-source models are based on invoking their official APIs, while for open-source models, we utilize their publicly available code and model parameters, and perform the inference on 8 A800-80G GPUs. For TriviaQA, OpenbookQA, HellaSwag, and SocialIQA, we experiment on the development set since the test set is not publicly released. While for other datasets, we experiment on the test set. To reproduce our experiments, we also publicly release our experimental code and data in [https://github.com/RUCAIBox/LLMSurvey/tree/main/Experiments](https://github.com/RUCAIBox/LLMSurvey/tree/main/Experiments).

## Links

- Previous part: [7.4.1 Experimental Settings (part 4)](/papers/llm-survey/7-4-1-experimental-settings-part-4.md)
- Next section: [7.4.2 Results Analysis and Findings](/papers/llm-survey/7-4-2-results-analysis-and-findings-part-1.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
