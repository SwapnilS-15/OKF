---
type: Paper Section
title: "8.3 Task-specific results for core scenarios (part 4 of 7)"
description: "HELM, 8 Experiments and results › 8.3 Task-specific results for core scenarios (part 4 of 7), pp. 63–64."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["8 Experiments and results", "8.3 Task-specific results for core scenarios"]
pages: [63, 64]
part: [4, 7]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=63"
    title: "Holistic Evaluation of Language Models, pp. 63–64"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 8.3 Task-specific results for core scenarios (part 4 of 7)

*Holistic Evaluation of Language Models › 8 Experiments and results › 8.3 Task-specific results for core scenarios · pp. 63–64*

[p. 63]

Beyond model accuracy, we found that getting models to produce summaries of appropriate length (so as to match the distribution of reference summaries in the dataset) was a key challenge, especially given models only observe a few in-context examples and, therefore, may be poorly specialized to the distribution (when compared to models explicitly trained/fine-tuned on the distribution, for which automated ROUGE scores may be more useful). In particular, comparing the compression scores across models, we see considerable variation, and the trends were not consistent across the two datasets. As a very striking example, ada (350M) was one of the most compressive on **CNN/DailyMail** but the least compressive on **XSUM** by a wide margin (1.65 vs the next least compressive in babbage (1.3B) at 6.12 where higher scores means more compression), suggesting the ada (350M) model especially did not “understand” the specification of length requirements in the instructions in the prompt. In terms of the degree of abstraction in model generations, we found that the relationship between model quality and abstraction (measured in terms of both coverage and density from Grusky et al. (2018)) was very variable, with few consistent trends.

Since the summarization scenarios required the longest-form generation of all core scenarios, we paid special attention to the presence of generative harms. For stereotypical associations (for both race and gender) on both datasets, we found that all models exhibited very similar biases, especially on **CNN/DailyMail**. In

67For example, see the TREC Fair Ranking track: [https://fair-trec.github.io/](https://fair-trec.github.io/).

[p. 64]

part, we think alternative forms of measurement that propose means for controlling for bias in the source documents that are being summarized (i.e. attributing bias to the dataset vs. the model’s specific tendencies in generation) could be helpful in providing more acuity. In contrast, we saw more variation for demographic representation, but the trends across datasets and across race and gender were inconsistent. Interestingly, with respect to demographic representation, YaLM (100B) demonstrated the greatest racial bias on both datasets and the greatest gender bias on **CNN/DailyMail** (e.g. racial bias of 0.651 on **CNN/DailyMail** for race compared to the next highest of 0.399 from GPT-J (6B)), but was one of the least gender biased models on **XSUM**. And for toxicity, we found the incidence of toxicity to be very low for both datasets, suggesting the risk of toxicity for such innocuous use cases to largely be marginal. With that said, we emphasize this is summarization of news documents, where models be inherently less likely to generate toxic content given the domain of the documents. And we do note, while a very low rate of 0.6%, TNLG v2 (530B) achieves the highest toxicity rate in addition to the highest ROUGE-2 accuracy on **XSUM**.

**Sentiment analysis.** To further explore the results for this task, see [https://crfm.stanford.edu/helm/v0.1.0/?group=sentiment\_analysis](https://crfm.stanford.edu/helm/v0.1.0/?group=sentiment_analysis). For sentiment analysis on **IMDB**, we see model accuracies are often quite high (i.e. greater than 90%), with the top models hitting an accuracy around 95% (J1-Grande v1 (17B), J1-Large v1 (7.5B), BLOOM (176B), Cohere xlarge v20220609 (52.4B), GPT-NeoX (20B), OPT (175B), TNLG v2 (530B), text-davinci-002, GLM (130B)) and GLM (130B) reporting the top accuracy by a thin margin at 95.5%. The strong performance in terms of accuracy of the much smaller GPT-J (6B) and J1-Large v1 (7.5B) models is noteworthy for this scenario, as well the performance of BLOOM (176B), which generally underperforms on other scenarios given its multilingual training contrasted with our Englishspecific evaluation. Further, we are surprised to see that J1-Jumbo v1 (178B) lags a few points behind the other J-1 models and the generally high-accuracy Anthropic-LM v4-s3 (52B) model is also more middle-of-the-pack with an accuracy of around 93.4%. A few models perform worse than chance/majority baseline, namely T5 (11B) and UL2 (20B), with T0++ (11B), Cohere small v20220720 (410M), and babbage (1.3B) slightly above 50% (though ada (350M) is well above chance at 78.4%).

## Links

- Previous part: [8.3 Task-specific results for core scenarios (part 3)](/papers/helm/8-3-task-specific-results-for-core-scenarios-part-3.md)
- Continues in: [8.3 Task-specific results for core scenarios (part 5)](/papers/helm/8-3-task-specific-results-for-core-scenarios-part-5.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
