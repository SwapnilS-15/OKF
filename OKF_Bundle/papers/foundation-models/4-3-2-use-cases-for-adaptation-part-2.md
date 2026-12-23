---
type: Paper Section
title: "4.3.2 Use cases for adaptation. (part 2 of 2)"
description: "Foundation Models report, 4 TECHNOLOGY › 4.3 Adaptation › 4.3.2 Use cases for adaptation. (part 2 of 2), pp. 88–89."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["4 TECHNOLOGY", "4.3 Adaptation", "4.3.2 Use cases for adaptation."]
pages: [88, 89]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=88"
    title: "On the Opportunities and Risks of Foundation Models, pp. 88–89"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.3.2 Use cases for adaptation. (part 2 of 2)

*On the Opportunities and Risks of Foundation Models › 4 TECHNOLOGY › 4.3 Adaptation › 4.3.2 Use cases for adaptation. · pp. 88–89*

[p. 88]

**Domain specialization.** In addition to task specialization, it is often necessary to specialize a foundation model to a particular domain (such as legal documents), without limiting the breadth of tasks the foundation model can accomplish. This specialization induces a mismatch between the foundation model training and adaptation data distributions (§4.8: robustness) which may require new adaptation methods to handle. Prior works have found that diverse and general pretraining data can cause negative transfer for current adaptation methods. For example, Cole et al. [2021] shows that fine-tuning a model pretrained only on the iNaturalist animal classification dataset provides better downstream performance than fine-tuning a model pretrained on iNaturalist along with 750K other images; similarly LegalBERT [Chalkidis et al. 2020], which is pretrained only on legal documents, improves over BERT [Devlin et al. 2019], which is trained on a much more diverse training set on the downstream task of text classification and sequence tagging in legal documents. One approach to domain specialization is to include an intermediate adaptation step, where the foundation model continues training on unlabeled data from the specialized domain. For instance, this approach improves the downstream performance significantly for satellite images and specialized text topics [Reed et al. 2021; Gururangan et al. 2020]. However, continual foundation model training may perform worse than re-training from scratch in certain domains such as legal documents [Chalkidis et al. 2020]. Elucidating the scenarios in which continual training does or does not benefit performance is an important direction for future work.

**Local model editing.** In some settings, it is useful to adapt a foundation model locally, meaning that the model’s predictive distribution should be adapted only for a single input or a local

[p. 89]

neighborhood around a single input, without changing the model’s behavior for unrelated inputs. For example, when a foundation model produces an especially problematic mistranslation for a particular input phrase and target language, it is desirable to correct this mistranslation without affecting the model’s behavior for unrelated phrases. Past work has studied the problem of applying approximately localized updates to large neural networks through new pretraining objectives that enable easy editing with standard gradient descent [Sinitsin et al. 2020], higher-order networks that predict parameter edits for an underlying model [Cao et al. 2021; Mitchell et al. 2021; Hase et al. 2021], and constrained fine-tuning procedures [Zhu et al. 2020]. However, existing methods vary in the reliability with which they can perform model edits without damaging global model performance. Furthermore, scaling these methods to massive foundation models is not straightforward due to their size and the computational cost of training objectives that require computing higher-order gradients [Sinitsin et al. 2020; Cao et al. 2021; Mitchell et al. 2021].

**Applying constraints.** There are settings in which foundation models need to be adapted to satisfy privacy constraints. For instance, Carlini et al. [2021] demonstrated that existing foundation models are able to memorize sensitive information in the training data and can regurgitate such data when queried via standard APIs. While this phenomenon calls for improved data curation, developing adaptation procedures which eliminate or reduce the influence of specific data examples on the trained model would be a complementary solution. Improved adaptation strategies (along with better pretraining methods) in this direction will also benefit institutions working with foundation models under the General Data Protection Regulation (GDPR), as the mandate gives users the right to be forgotten. While research on the topic of machine unlearning [Bourtoule et al. 2019; Cao and Yang 2015] has started to gain traction, the problem has not yet been studied in depth for foundation models. In addition, foundation models trained on less curated internet data have been shown to exhibit harmful biases targeting specific groups (e.g., gender and racial bias) [Bender et al. 2021; Basta et al. 2019; Kurita et al. 2019; Sheng et al. 2019] and can produce toxic outputs [Gehman et al. 2020] (§5.2: misuse). While strategies such as further fine-tuning the foundation model on carefully curated datasets (for potentially multiple generations) [Solaiman and Dennison 2021] or applying controllable generation techniques [Keskar et al. 2019] have shown some success in mitigating harmful behavior, a framework for training equitable and safe foundation models (§5.1: fairness) will likely require further research with a collective effort across the data collection, training, and adaptation phases as well as consultation with domain experts.

## Links

- Previous part: [4.3.2 Use cases for adaptation. (part 1)](/papers/foundation-models/4-3-2-use-cases-for-adaptation-part-1.md)
- Next section: [4.3.3 A long-term goal for foundation model adaptation research.](/papers/foundation-models/4-3-3-a-long-term-goal-for-foundation-model-adaptation.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
