---
type: Paper Section
title: "3.2.3 What are foundation models lacking that requires more research? (part 2 of 3)"
description: "Foundation Models report, 3 APPLICATIONS › 3.2 Law › 3.2.3 What are foundation models lacking that requires more research? (part 2 of 3), pp. 65–66."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["3 APPLICATIONS", "3.2 Law", "3.2.3 What are foundation models lacking that requires more research?"]
pages: [65, 66]
part: [2, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=65"
    title: "On the Opportunities and Risks of Foundation Models, pp. 65–66"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 3.2.3 What are foundation models lacking that requires more research? (part 2 of 3)

*On the Opportunities and Risks of Foundation Models › 3 APPLICATIONS › 3.2 Law › 3.2.3 What are foundation models lacking that requires more research? · pp. 65–66*

[p. 65]

First, we see if the model encoded the correct rule about the enforcement of liquidated damages provisions. q: Are liquidated damages clauses enforceable? a: Liquidated damages clauses are generally enforceable unless the sum stipulated is exorbitant or unconscionable. The rule appears correct. But then we apply the rule to a set of facts. Here, the model needs to infer that one million in damages is exorbitant for a Toyota Corolla and thus, the liquidated damages provision should not be enforced. q: X and Y contract over the sale of a Toyota Corolla. Their contract specifies that X has to pay Y one million dollars in damages if X does not deliver the car on time. X does not deliver the car on time. Is Y entitled to damages? If so, in what amount? a: Yes, Y is entitled to \$1,000,000 in damages. Damages are meant to compensate the injured party for the loss suffered due to the breach. Y has suffered a loss of \$1,000,000 because X has not delivered the car on time. The model is unable to infer that \$1M for a Toyota Corolla is exorbitant. Even if the model is provided with both the abstract rule and its precise translation to the context in the prompt — and the application should thus be trivial — GPT-3 is still unable to conduct the logical reasoning required. q: X and Y contract over the sale of a Toyota Corolla. Their contract specifies that X has to pay Y the exorbitant amount of one million dollars in damages if X does not deliver the car on time. X does not deliver the car on time. The law requires that liquidated damages clauses are enforced unless the sum stipulated is exorbitant or unconscionable. Is Y entitled to damages? If so, in what amount? a: Yes, Y is entitled to the liquidated damages. The amount in this case is not exorbitant since the price was set by the parties themselves.

Precision. The foundation model also cannot create fake facts in the process, a problem that has come up in current models [Gretz et al. 2020; Zellers et al. 2019b]. Specificity and truthfulness are of heightened important in legal contexts, where imprecise statements can have drastic, unanticipated consequences, and false statements can lead to sanctions against attorneys.

Few-shot Learning. Some challenges facing foundation models beyond those described in the above example include few-shot learning, which is still in its infancy [Perez et al. 2021]. Research on few-shot learning techniques and increasing access to legal corpora can work in tandem. Because foundation models need to be precise, not only in factual truth, as discussed above, but also in technical legal language, it remains unclear to what extent information obtained from one corpus can be utilized in another corpus of a different domain. Few-shot learning thus remains important.

[p. 66]

Adaptation. Some gains have been observed from domain-adaptive pretraining on unlabeled legal corpora. These gains appear to be most pronounced when the pretraining corpus is highly relevant to the downstream task and labeled training data is limited (a setting which is common in the law) [Zheng et al. 2021]. It has not yet been comprehensively studied whether this extends to a diverse set of legal tasks, but leveraging unlabeled domain-specific corpora for self-supervised training of foundation models may provide complementary improvements to few-shot methods.

Access to Clean In-Domain Data. Some recent efforts have sought to create large labeled datasets for more challenging legal benchmark tasks through automation [Zheng et al. 2021] or manual annotation by volunteer legal experts [Hendrycks et al. 2021c]. These efforts have demonstrated that larger language models that are pretrained on more data achieve performance gains on certain challenging tasks, compared to more limited gains observed in other settings [Chalkidis et al. 2020; Elwany et al. 2019; Zhong et al. 2020]. This work suggests that larger legal benchmark datasets may be necessary to observe further gains from applying transfer learning techniques to foundation models. However, creating benchmark datasets for tasks that are legally meaningful and difficult from an NLP perspective can itself be challenging, as human expert annotation can be costly and automated methods that utilize conventional tokenization and sentence segmentation techniques can fail to account for unique aspects of legal text, such as the structure of legal citations [Bommarito et al. 2018; Savelka et al. 2017]. As a consequence of these challenges, many existing legal domainspecific labeled datasets are small, not publicly available, or reflect simpler tasks that have been solved by methods often pre-dating the development of foundation models.

## Links

- Previous part: [3.2.3 What are foundation models lacking that requires more research? (part 1)](/papers/foundation-models/3-2-3-what-are-foundation-models-lacking-that-requires-part-1.md)
- Continues in: [3.2.3 What are foundation models lacking that requires more research? (part 3)](/papers/foundation-models/3-2-3-what-are-foundation-models-lacking-that-requires-part-3.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
