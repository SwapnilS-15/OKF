---
type: Paper Section
title: "3.2.3 What are foundation models lacking that requires more research? (part 1 of 3)"
description: "Foundation Models report, 3 APPLICATIONS › 3.2 Law › 3.2.3 What are foundation models lacking that requires more research? (part 1 of 3), pp. 63–65."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["3 APPLICATIONS", "3.2 Law", "3.2.3 What are foundation models lacking that requires more research?"]
pages: [63, 65]
part: [1, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=63"
    title: "On the Opportunities and Risks of Foundation Models, pp. 63–65"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 3.2.3 What are foundation models lacking that requires more research? (part 1 of 3)

*On the Opportunities and Risks of Foundation Models › 3 APPLICATIONS › 3.2 Law › 3.2.3 What are foundation models lacking that requires more research? · pp. 63–65*

[p. 63]

To illustrate the deficiencies current foundation models need to overcome in order to be realistically deployed, we consider as an example the automatic creation of a legal brief to submit to a court.

A brief lays out the arguments to a judge before a hearing. Once a party has filed an opening brief, the opposing party files a response. The judge then evaluates the briefs and asks questions of both parties at a hearing before making a decision. Figure 14 visualizes the structure of such a legal brief with some of its characteristic features.

An automated brief generation mechanism might take as context relevant documents and facts of a case (as specified by an attorney) as well as a rough sketch of the desired outcome. It would then generate a legal brief with complex legal arguments to submit to the court.

Long Documents and Narratives. To achieve this goal, the model must be able to read long contexts and produce long narratives. Legal documents tend to be far longer than documents in any other context. The average U.S. Supreme Court opinion contains around 4,700 words, a brief on the merits to the Supreme Court can have as many as 15,000 words, a law review article often contains 20,000 to 30,000 words, parole transcripts can be hundreds of pages long [Bell et al. 2021], and trial records can be even longer. Current foundation models have struggled with such long contexts and outputs (see §4.1: modeling for more discussion).

Retrieval, Concept Drift, Argument Formation, and Logical Reasoning. In addition to reading casespecific documents, the foundation model must retrieve the relevant case law and understand which

37https://www.americanbar.org/groups/public\_education/publications/teaching-legal-docs/how-to-read-a-u-s– supreme-court-opinion/

38https://www.supremecourt.gov/casehand/courtspecchart02162010.aspx

39https://www.stanfordlawreview.org/submissions/article-submissions/

[p. 64]

Fig. 14. An extract from a fictional brief written by one of the authors of this work. The prototypical form that law students are instructed to write a brief involves: (1) introducing the argument; (2) stating the legal rule in a persuasive manner; (3) applying the legal rule to the facts of the case; (4) persuasively concluding the argument. This often involves information retrieval and paraphrasing from both prior cases and the facts of the current case.

case law is still valid and which has been overruled, taking into account potential concept drift since it was trained. More work in editing grounded information in foundation models will be required as case law evolves [De Cao et al. 2021]. Using retrieved legal standards, the foundation model must then understand how to weave them into a persuasive argument. Emerging research has studied ways of using foundation models to measure, detect, and generate persuasive texts [Duerr and Gloor 2021; Li et al. 2020a; Longpre et al. 2019], which may provide stepping stones towards this goal.

But legal briefing also requires the ability to identify a relevant legal rule and determine how it applies to a new situation. For example, Holzenberger et al.[2020] provide a dataset and methodology for evaluating this ability in current models based on the tax code. Given a set of tax code rules and a description of someone’s situation, the model must determine how the rules apply to the individual in order to determine what their tax liability is. Holzenberger et al. [2020] found that domain experts can express the relevant tax law as a prolog solver to determine an individual’s tax liability with perfect accuracy. However, they found that simply using a BERT model, even when pretrained on in-domain legal text, was not sufficient to allow the model to deduce and apply the relevant rules, a process also referred to as “legal reasoning.”

40For example, a rule might look like, “In the case of an individual who is not married and is not a surviving spouse, paragraphs (1) and (2) shall be applied by substituting ‘\$750’ for ‘\$600’.” US Internal Revenue Code (IRC) §63(f )(3).

[p. 65]

These challenges can further be illustrated through a real exchange with GPT-3, demonstrating that current models are unable to perform even comparatively simple tasks involving legal reasoning.

Legal Reasoning with GPT-3.

“Liquidated damages” are a form of monetary compensation for a breach of contract that the parties specify in their agreement. In general, courts in the U.S. will not enforce liquidated damages provisions if the amount stipulated in the contract is so high that it acts as a form of punishment, rather than to be merely compensatory.

## Links

- Continues in: [3.2.3 What are foundation models lacking that requires more research? (part 2)](/papers/foundation-models/3-2-3-what-are-foundation-models-lacking-that-requires-part-2.md)
- Parent section: [3.2 Law](/papers/foundation-models/3-2-law-part-1.md)
- Previous section: [3.2.2 How can foundation models uniquely help?](/papers/foundation-models/3-2-2-how-can-foundation-models-uniquely-help.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
