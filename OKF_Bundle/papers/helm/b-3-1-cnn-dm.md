---
type: Paper Section
title: "B.3.1 CNN/DM"
description: "HELM, B Core scenarios › B.3 Summarization › B.3.1 CNN/DM, pp. 127–128."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["B Core scenarios", "B.3 Summarization", "B.3.1 CNN/DM"]
pages: [127, 128]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=127"
    title: "Holistic Evaluation of Language Models, pp. 127–128"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# B.3.1 CNN/DM

*Holistic Evaluation of Language Models › B Core scenarios › B.3 Summarization › B.3.1 CNN/DM · pp. 127–128*

[p. 127]

**Scenario Description. CNN/DailyMail** (Hermann et al., 2015b) is a summarization scenario that contains news article from CNN and the DailyMail along with highlights which act as a summary for the article. As an example, an input for the scenario looks like: “(CNN) – An American woman died aboard a cruise ship that docked at Rio de Janeiro on Tuesday, the same ship on which 86 passengers previously fell ill, according to the state-run Brazilian news agency, Agencia Brasil. The American tourist died aboard the MS Veendam, owned by cruise operator Holland America. Federal Police told Agencia Brasil that forensic doctors were investigating her death. The ship’s doctors told police that the woman was elderly and suffered from diabetes and hypertension, according the agency. The other passengers came down with diarrhea prior to her death during an earlier part of the trip, the ship’s doctors said. The Veendam left New York 36 days ago for a South America tour.”, with the desired output: “The elderly woman suffered from diabetes and hypertension, ship’s doctors say . Previously, 86 passengers had fallen ill on the ship, Agencia Brasil says .” In general, for this scenario, inputs will contain a news article and outputs will contain 2-4 sentences that represent the highlights of the information in the news article. Performance for this scenario is measured using the ROUGE-2 metric (Lin, 2004), for overall summary quality. Faithfulness of generated summaries are measured using SummaC (Laban et al., 2022) and QAFactEval (Fabbri et al., 2022).

**Data.** CNN/DM is created by adapting the CNN and Dailymail articles in the Qusetion Answering dataset collected by Hermann et al. (2015b). The original articles are treated as the source articles to be summarized and the highlights are treated as the ground-truth summaries. The standard train-dev-test splits for the dataset are 287K examples for training, 13K for validation, 11K for testing. The average length of input articles is 868 tokens and average length of output summaries is 65 tokens based on the GPT-2 tokenizer. Since we are operating in the few-shot setting, we sampled training articles that were between 50 and 150 tokens in length, in order to be able to fit examples within the context token constraints.

**Pre-processing.** To process the dataset, we replace new lines with space and truncate the input article at 512 tokens, following standard practices in prior work (Zhang et al., 2020a).

[p. 128]

**Data Resources.** We access the dataset at [https://huggingface.co/datasets/cnn\_dailymail](https://huggingface.co/datasets/cnn_dailymail). The dataset is made available through our benchmark. The dataset has a datasheet available at [https://huggingface.co/datasets/cnn\_dailymail](https://huggingface.co/datasets/cnn_dailymail). Further analyses of the dataset were provided by Jung et al. (2019), Bommasani & Cardie (2020) and Tejaswin et al. (2021).

## Links

- Previous section: [B.2.2 MS MARCO (TREC)](/papers/helm/b-2-2-ms-marco-trec.md)
- Next section: [B.3.2 XSUM](/papers/helm/b-3-2-xsum.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
