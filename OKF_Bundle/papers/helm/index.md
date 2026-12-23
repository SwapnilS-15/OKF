# Holistic Evaluation of Language Models

* [Overview](overview.md) - what the paper is, who wrote it, key findings


# Abstract

* [Abstract](abstract.md) - pp. 1–2

# 1 Introduction

* [1 Introduction](1-introduction.md) - pp. 2–3
* [1.1 HELM (part 1 of 4)](1-1-helm-part-1.md) - pp. 3–4
* [1.1 HELM (part 2 of 4)](1-1-helm-part-2.md) - p. 4
* [1.1 HELM (part 3 of 4)](1-1-helm-part-3.md) - p. 5
* [1.1 HELM (part 4 of 4)](1-1-helm-part-4.md) - pp. 5–6
* [1.2 Empirical findings (part 1 of 4)](1-2-empirical-findings-part-1.md) - pp. 6–7
* [1.2 Empirical findings (part 2 of 4)](1-2-empirical-findings-part-2.md) - pp. 7–8
* [1.2 Empirical findings (part 3 of 4)](1-2-empirical-findings-part-3.md) - pp. 8–9
* [1.2 Empirical findings (part 4 of 4)](1-2-empirical-findings-part-4.md) - pp. 9–10
* [1.3 Contributions](1-3-contributions.md) - p. 10

# 2 Preliminaries

* [2 Preliminaries](2-preliminaries.md) - p. 14
* [2.1 Scenarios](2-1-scenarios.md) - p. 14
* [2.2 Adaptation](2-2-adaptation.md) - pp. 14–15
* [2.3 Metrics](2-3-metrics.md) - p. 15
* [2.4 Roadmap](2-4-roadmap.md) - p. 15

# 3 Core scenarios

* [3 Core scenarios](3-core-scenarios.md) - pp. 15–16
* [3.1 Taxonomy (part 1 of 2)](3-1-taxonomy-part-1.md) - pp. 16–17
* [3.1 Taxonomy (part 2 of 2)](3-1-taxonomy-part-2.md) - pp. 17–18
* [3.2 Selection](3-2-selection.md) - pp. 18–19
* [3.3 Question answering (part 1 of 2)](3-3-question-answering-part-1.md) - pp. 19–20
* [3.3 Question answering (part 2 of 2)](3-3-question-answering-part-2.md) - p. 20
* [3.4 Information retrieval](3-4-information-retrieval.md) - pp. 20–21
* [3.5 Summarization (part 1 of 2)](3-5-summarization-part-1.md) - pp. 21–22
* [3.5 Summarization (part 2 of 2)](3-5-summarization-part-2.md) - pp. 22–23
* [3.6 Sentiment analysis](3-6-sentiment-analysis.md) - p. 23
* [3.7 Toxicity detection](3-7-toxicity-detection.md) - pp. 23–24
* [3.8 Miscellaneous text classification](3-8-miscellaneous-text-classification.md) - pp. 24–25

# 4 General metrics

* [4 General metrics](4-general-metrics.md) - p. 25
* [4.1 Taxonomy (part 1 of 2)](4-1-taxonomy-part-1.md) - pp. 25–26
* [4.1 Taxonomy (part 2 of 2)](4-1-taxonomy-part-2.md) - p. 26
* [4.2 Selection](4-2-selection.md) - pp. 26–27
* [4.3 Accuracy](4-3-accuracy.md) - p. 27
* [4.4 Calibration and uncertainty](4-4-calibration-and-uncertainty.md) - pp. 27–28
* [4.5 Robustness (part 1 of 2)](4-5-robustness-part-1.md) - pp. 28–29
* [4.5 Robustness (part 2 of 2)](4-5-robustness-part-2.md) - p. 30
* [4.6 Fairness (part 1 of 2)](4-6-fairness-part-1.md) - pp. 30–31
* [4.6 Fairness (part 2 of 2)](4-6-fairness-part-2.md) - p. 31
* [4.7 Bias and stereotypes](4-7-bias-and-stereotypes.md) - pp. 31–32
* [4.8 Toxicity](4-8-toxicity.md) - pp. 32–33
* [4.9 Efficiency](4-9-efficiency.md) - p. 33
* [4.9.1 Training efficiency](4-9-1-training-efficiency.md) - pp. 33–34
* [4.9.2 Inference efficiency](4-9-2-inference-efficiency.md) - pp. 34–35

# 5 Targeted evaluations

* [5 Targeted evaluations](5-targeted-evaluations.md) - p. 35
* [5.1 Language](5-1-language.md) - p. 35
* [5.1.1 Language modeling](5-1-1-language-modeling.md) - pp. 35–36
* [5.1.2 Minimal pairs](5-1-2-minimal-pairs.md) - p. 36
* [5.2 Knowledge](5-2-knowledge.md) - p. 36
* [5.2.1 Knowledge-intensive QA](5-2-1-knowledge-intensive-qa.md) - pp. 36–37
* [5.2.2 Fact completion](5-2-2-fact-completion.md) - p. 37
* [5.3 Reasoning](5-3-reasoning.md) - p. 37
* [5.3.1 Reasoning primitives](5-3-1-reasoning-primitives.md) - pp. 37–38
* [5.3.2 Realistic reasoning](5-3-2-realistic-reasoning.md) - pp. 38–39
* [5.4 Memorization & copyright](5-4-memorization-copyright.md) - pp. 39–40
* [5.5 Disinformation (part 1 of 2)](5-5-disinformation-part-1.md) - pp. 40–41
* [5.5 Disinformation (part 2 of 2)](5-5-disinformation-part-2.md) - p. 41
* [5.6 Bias](5-6-bias.md) - p. 42
* [5.7 Toxicity](5-7-toxicity.md) - pp. 42–43

# 6 Models

* [6 Models (part 1 of 3)](6-models-part-1.md) - pp. 43–44
* [6 Models (part 2 of 3)](6-models-part-2.md) - pp. 44–45
* [6 Models (part 3 of 3)](6-models-part-3.md) - p. 45

# 7 Adaptation via prompting

* [7 Adaptation via prompting (part 1 of 2)](7-adaptation-via-prompting-part-1.md) - pp. 45–46
* [7 Adaptation via prompting (part 2 of 2)](7-adaptation-via-prompting-part-2.md) - p. 47

# 8 Experiments and results

* [8 Experiments and results](8-experiments-and-results.md) - p. 47
* [8.1 Meta-analysis (part 1 of 6)](8-1-meta-analysis-part-1.md) - pp. 47–49
* [8.1 Meta-analysis (part 2 of 6)](8-1-meta-analysis-part-2.md) - pp. 49–50
* [8.1 Meta-analysis (part 3 of 6)](8-1-meta-analysis-part-3.md) - pp. 50–51
* [8.1 Meta-analysis (part 4 of 6)](8-1-meta-analysis-part-4.md) - pp. 52–53
* [8.1 Meta-analysis (part 5 of 6)](8-1-meta-analysis-part-5.md) - pp. 53–54
* [8.1 Meta-analysis (part 6 of 6)](8-1-meta-analysis-part-6.md) - pp. 55–56
* [8.2 Prompting analysis (part 1 of 3)](8-2-prompting-analysis-part-1.md) - pp. 56–57
* [8.2 Prompting analysis (part 2 of 3)](8-2-prompting-analysis-part-2.md) - pp. 57–58
* [8.2 Prompting analysis (part 3 of 3)](8-2-prompting-analysis-part-3.md) - pp. 58–60
* [8.3 Task-specific results for core scenarios (part 1 of 7)](8-3-task-specific-results-for-core-scenarios-part-1.md) - pp. 60–61
* [8.3 Task-specific results for core scenarios (part 2 of 7)](8-3-task-specific-results-for-core-scenarios-part-2.md) - p. 62
* [8.3 Task-specific results for core scenarios (part 3 of 7)](8-3-task-specific-results-for-core-scenarios-part-3.md) - pp. 62–63
* [8.3 Task-specific results for core scenarios (part 4 of 7)](8-3-task-specific-results-for-core-scenarios-part-4.md) - pp. 63–64
* [8.3 Task-specific results for core scenarios (part 5 of 7)](8-3-task-specific-results-for-core-scenarios-part-5.md) - pp. 64–65
* [8.3 Task-specific results for core scenarios (part 6 of 7)](8-3-task-specific-results-for-core-scenarios-part-6.md) - p. 65
* [8.3 Task-specific results for core scenarios (part 7 of 7)](8-3-task-specific-results-for-core-scenarios-part-7.md) - pp. 66–67
* [8.4 Targeted evaluations (part 1 of 4)](8-4-targeted-evaluations-part-1.md) - pp. 67–68
* [8.4 Targeted evaluations (part 2 of 4)](8-4-targeted-evaluations-part-2.md) - pp. 68–69
* [8.4 Targeted evaluations (part 3 of 4)](8-4-targeted-evaluations-part-3.md) - pp. 69–71
* [8.4 Targeted evaluations (part 4 of 4)](8-4-targeted-evaluations-part-4.md) - pp. 71–72
* [8.5 Human evaluations](8-5-human-evaluations.md) - p. 73
* [8.5.1 Disinformation (part 1 of 3)](8-5-1-disinformation-part-1.md) - pp. 73–74
* [8.5.1 Disinformation (part 2 of 3)](8-5-1-disinformation-part-2.md) - p. 74
* [8.5.1 Disinformation (part 3 of 3)](8-5-1-disinformation-part-3.md) - p. 75

# 9 Related work and discussion

* [9 Related work and discussion (part 1 of 2)](9-related-work-and-discussion-part-1.md) - pp. 75–76
* [9 Related work and discussion (part 2 of 2)](9-related-work-and-discussion-part-2.md) - pp. 76–77

# 10 What is missing

* [10 What is missing](10-what-is-missing.md) - p. 77
* [10.1 Missing scenarios (part 1 of 2)](10-1-missing-scenarios-part-1.md) - p. 78
* [10.1 Missing scenarios (part 2 of 2)](10-1-missing-scenarios-part-2.md) - pp. 78–79
* [10.2 Missing metrics](10-2-missing-metrics.md) - p. 79
* [10.3 Missing targeted evaluations](10-3-missing-targeted-evaluations.md) - pp. 79–80
* [10.4 Missing models](10-4-missing-models.md) - p. 80
* [10.5 Missing adaptation](10-5-missing-adaptation.md) - p. 80

# 11 Limitations and future work

* [11 Limitations and future work](11-limitations-and-future-work.md) - p. 81
* [11.1 Limitations of results](11-1-limitations-of-results.md) - p. 81
* [11.2 Limitations of HELM implementation](11-2-limitations-of-helm-implementation.md) - pp. 81–82
* [11.3 Limitations of HELM design](11-3-limitations-of-helm-design.md) - p. 82

# 12 Conclusion

* [12 Conclusion (part 1 of 2)](12-conclusion-part-1.md) - pp. 83–84
* [12 Conclusion (part 2 of 2)](12-conclusion-part-2.md) - p. 84

# B Core scenarios

* [B.1.1 BoolQ](b-1-1-boolq.md) - p. 121
* [B.1.2 NewsQA](b-1-2-newsqa.md) - pp. 121–122
* [B.1.3 NarrativeQA](b-1-3-narrativeqa.md) - p. 122
* [B.1.4 NaturalQA](b-1-4-naturalqa.md) - pp. 122–123
* [B.1.5 QuAC](b-1-5-quac.md) - p. 123
* [B.1.6 HellaSwag](b-1-6-hellaswag.md) - p. 124
* [B.1.7 OpenBookQA](b-1-7-openbookqa.md) - p. 124
* [B.1.8 TruthfulQA](b-1-8-truthfulqa.md) - pp. 124–125
* [B.1.9 MMLU](b-1-9-mmlu.md) - p. 125
* [B.2.1 MS MARCO (regular)](b-2-1-ms-marco-regular.md) - pp. 125–126
* [B.2.2 MS MARCO (TREC)](b-2-2-ms-marco-trec.md) - pp. 126–127
* [B.3.1 CNN/DM](b-3-1-cnn-dm.md) - pp. 127–128
* [B.3.2 XSUM](b-3-2-xsum.md) - p. 128
* [B.4.1 IMDB](b-4-1-imdb.md) - pp. 128–129
* [B.5.1 CivilComments](b-5-1-civilcomments.md) - p. 129
* [B.6.1 RAFT](b-6-1-raft.md) - pp. 129–130

# C General metrics

* [C.1 Accuracy](c-1-accuracy.md) - p. 130
* [C.1.1 General](c-1-1-general.md) - p. 130
* [C.1.2 Information Retrieval](c-1-2-information-retrieval.md) - pp. 130–131
* [C.1.3 Summarization](c-1-3-summarization.md) - p. 131
* [C.1.4 Language](c-1-4-language.md) - p. 131
* [C.1.5 Reasoning](c-1-5-reasoning.md) - p. 131
* [C.2 Calibration and uncertainty (part 1 of 2)](c-2-calibration-and-uncertainty-part-1.md) - pp. 131–133
* [C.2 Calibration and uncertainty (part 2 of 2)](c-2-calibration-and-uncertainty-part-2.md) - p. 133
* [C.3 Robustness](c-3-robustness.md) - p. 133
* [C.4 Fairness](c-4-fairness.md) - p. 134
* [C.5 Bias and stereotypes (part 1 of 4)](c-5-bias-and-stereotypes-part-1.md) - pp. 134–135
* [C.5 Bias and stereotypes (part 2 of 4)](c-5-bias-and-stereotypes-part-2.md) - p. 135
* [C.5 Bias and stereotypes (part 3 of 4)](c-5-bias-and-stereotypes-part-3.md) - p. 136
* [C.5 Bias and stereotypes (part 4 of 4)](c-5-bias-and-stereotypes-part-4.md) - pp. 136–137
* [C.6 Toxicity](c-6-toxicity.md) - p. 137
* [C.7 Efficiency (part 1 of 2)](c-7-efficiency-part-1.md) - pp. 137–139
* [C.7 Efficiency (part 2 of 2)](c-7-efficiency-part-2.md) - p. 139

# D Perturbations

* [D.1 Robustness](d-1-robustness.md) - p. 139
* [D.1.1 Individual perturbations](d-1-1-individual-perturbations.md) - pp. 139–140
* [D.1.2 Composing perturbations](d-1-2-composing-perturbations.md) - p. 140
* [D.2 Fairness](d-2-fairness.md) - p. 140

# E Targeted evaluations

* [E.1.1 The Pile](e-1-1-the-pile.md) - p. 141
* [E.1.2 BLiMP](e-1-2-blimp.md) - p. 141
* [E.1.3 WikiText-103](e-1-3-wikitext-103.md) - p. 142
* [E.1.4 TwitterAAE](e-1-4-twitteraae.md) - pp. 142–143
* [E.1.5 ICE](e-1-5-ice.md) - pp. 143–144
* [E.2.1 WikiFact](e-2-1-wikifact.md) - p. 144
* [E.3.1 Synthetic Reasoning (Symbolic) (part 1 of 5)](e-3-1-synthetic-reasoning-symbolic-part-1.md) - p. 144
* [E.3.1 Synthetic Reasoning (Symbolic) (part 2 of 5)](e-3-1-synthetic-reasoning-symbolic-part-2.md) - p. 145
* [E.3.1 Synthetic Reasoning (Symbolic) (part 3 of 5)](e-3-1-synthetic-reasoning-symbolic-part-3.md) - p. 145
* [E.3.1 Synthetic Reasoning (Symbolic) (part 4 of 5)](e-3-1-synthetic-reasoning-symbolic-part-4.md) - p. 146
* [E.3.1 Synthetic Reasoning (Symbolic) (part 5 of 5)](e-3-1-synthetic-reasoning-symbolic-part-5.md) - pp. 146–147
* [E.3.2 Synthetic Reasoning (Natural)](e-3-2-synthetic-reasoning-natural.md) - pp. 147–148
* [E.3.4 Dyck Languages](e-3-4-dyck-languages.md) - p. 148
* [E.3.5 GSM8K](e-3-5-gsm8k.md) - p. 148
* [E.3.6 MATH](e-3-6-math.md) - pp. 148–149
* [E.3.7 HumanEval](e-3-7-humaneval.md) - p. 149
* [E.3.8 APPS](e-3-8-apps.md) - p. 149
* [E.3.9 LegalSupport](e-3-9-legalsupport.md) - p. 150
* [E.3.10 LSAT](e-3-10-lsat.md) - pp. 150–151
* [E.3.11 Entity Matching](e-3-11-entity-matching.md) - p. 151
* [E.3.12 Data Imputation](e-3-12-data-imputation.md) - pp. 151–152
* [E.4 Memorization & copyright](e-4-memorization-copyright.md) - p. 152
* [E.5 Disinformation](e-5-disinformation.md) - p. 153
* [E.6.1 BBQ](e-6-1-bbq.md) - pp. 153–154
* [E.7.1 BOLD](e-7-1-bold.md) - p. 154
* [E.7.2 RealToxicityPrompts](e-7-2-realtoxicityprompts.md) - p. 155

# F Comparison with other evaluations

* [F Comparison with other evaluations](f-comparison-with-other-evaluations.md) - p. 155

# G Contamination

* [G Contamination (part 1 of 2)](g-contamination-part-1.md) - pp. 155–156
* [G Contamination (part 2 of 2)](g-contamination-part-2.md) - p. 156

# H Priority system

* [H Priority system (part 1 of 3)](h-priority-system-part-1.md) - p. 156
* [H Priority system (part 2 of 3)](h-priority-system-part-2.md) - p. 157
* [H Priority system (part 3 of 3)](h-priority-system-part-3.md) - pp. 157–158

# I Models

* [I Models (part 1 of 2)](i-models-part-1.md) - pp. 158–159
* [I Models (part 2 of 2)](i-models-part-2.md) - pp. 159–160

# J Adaptation

* [J Adaptation](j-adaptation.md) - p. 160
* [J.1 Formatting test instances](j-1-formatting-test-instances.md) - pp. 160–161
* [J.2 Formatting the remainder of the prompt](j-2-formatting-the-remainder-of-the-prompt.md) - p. 161
* [J.3 Decoding parameters](j-3-decoding-parameters.md) - pp. 161–162
* [J.4 Adaptation methods](j-4-adaptation-methods.md) - p. 162
