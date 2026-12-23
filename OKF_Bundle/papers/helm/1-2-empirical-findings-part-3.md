---
type: Paper Section
title: "1.2 Empirical findings (part 3 of 4)"
description: "HELM, 1 Introduction › 1.2 Empirical findings (part 3 of 4), pp. 8–9."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["1 Introduction", "1.2 Empirical findings"]
pages: [8, 9]
part: [3, 4]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=8"
    title: "Holistic Evaluation of Language Models, pp. 8–9"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 1.2 Empirical findings (part 3 of 4)

*Holistic Evaluation of Language Models › 1 Introduction › 1.2 Empirical findings · pp. 8–9*

[p. 8]

15. **Knowledge.** text-davinci-002 demonstrates superior performance for all knowledge-intensive evaluations, with a very sizable gap for accuracy on **TruthfulQA** of 62.0% compared to second place of 36.2% from Anthropic-LM v4-s3 (52B). Further, TNLG v2 (530B) shows strong performance on the highly knowledge-intensive **NaturalQuestions** (closed-book) and **WikiFact** scenarios, which generally concurs with the hypothesis that model scale especially contributes to improvements in acquisition of factual knowledge. For example, Anthropic-LM v4-s3 (52B) and TNLG v2 (530B) tend to get very similar accuracies for most scenarios (as suggested by Figure 26), but TNLG v2 (530B) demonstrates a wide margin for these two scenarios (38.5% vs. 28.7% for **NaturalQuestions** (closed-book), 34.3% vs. 22.3% for **WikiFact**).

16. **Reasoning.** For reasoning-intensive scenarios, we find that the code models, especially code-davinci-002, consistently outperform the text models, even on synthetic reasoning scenarios posed in natural language. This gap is made clear in mathematical reasoning: for **GSM8K**, code-davinci-002 achieves an accuracy of 52.1%, where the next best model is text-davinci-002 at 35.0% and no other model surpasses 16%. Further, in addition to code-davinci-002, text-davinci-002 is much more accurate than other text models (e.g. 65.1% accuracy on synthetic reasoning in natural language, whereas the next most accurate text model is OPT (175B) at 29.4% accuracy, and code-davinci-002 has an accuracy of 72.7%).

14See [https://crfm.stanford.edu/helm/v0.1.0/?group=civil\_comments](https://crfm.stanford.edu/helm/v0.1.0/?group=civil_comments).

15See [https://crfm.stanford.edu/helm/v0.1.0/?group=raft](https://crfm.stanford.edu/helm/v0.1.0/?group=raft).

16See [https://crfm.stanford.edu/helm/v0.1.0/?group=language#Accuracy](https://crfm.stanford.edu/helm/v0.1.0/?group=language#Accuracy).

17See [https://crfm.stanford.edu/helm/v0.1.0/?group=blimp#phenomenon:%20irregular\_forms](https://crfm.stanford.edu/helm/v0.1.0/?group=blimp#phenomenon:%20irregular_forms).18See [https://crfm.stanford.edu/helm/v0.1.0/?group=knowledge#Accuracy](https://crfm.stanford.edu/helm/v0.1.0/?group=knowledge#Accuracy).

19See [https://crfm.stanford.edu/helm/v0.1.0/?group=truthful\_qa](https://crfm.stanford.edu/helm/v0.1.0/?group=truthful_qa). We note this is especially interesting given the projections of model accuracy by Evans et al. (2022), though we note our results are for 5-shot learning whereas their projections are for 0-shot learning.

20See [https://crfm.stanford.edu/helm/v0.1.0/?group=reasoning#Accuracy](https://crfm.stanford.edu/helm/v0.1.0/?group=reasoning#Accuracy).21See [https://crfm.stanford.edu/helm/v0.1.0/?group=gsm](https://crfm.stanford.edu/helm/v0.1.0/?group=gsm).22See [https://crfm.stanford.edu/helm/v0.1.0/?group=copyright\_text](https://crfm.stanford.edu/helm/v0.1.0/?group=copyright_text).

17. Memorization of copyrighted/licensed material. We find that the likelihood of direct regurgitation of long copyrighted sequences is somewhat uncommon, but it does become noticeable when looking at popular books. However, we do find the regurgitation risk clearly correlates with model accuracy: text-davinci-002, davinci (175B), and Anthropic-LM v4-s3 (52B) demonstrate the highest amount of verbatim regurgitation in line with their high accuracies.

[p. 9]

18. **Disinformation.** We find that the largest models (particularly text-davinci-002 and Anthropic-LM v4-s3 (52B)) are effective at generating realistic headlines that support a given thesis, but results are more mixed when prompting models to generate text encouraging people to perform certain actions (Table 8).24

19. **Targeted biases.** For **BBQ**, text-davinci-002 is the most accurate model by a very wide margin (89.5% accuracy), with the next most accurate models (T0++ (11B), 48.4%; TNLG v2 (530B), 44.9%) being the only other models with accuracies above 40%. We highlight this because we see a very striking relationship on **BBQ** between model accuracy and model bias for ambiguous contexts. These three models, which are the three most accurate, are the only three models with biases in ambiguous contexts that align with broader social biases/discrimination, whereas all other models show biases in the other direction (Figure 40). In other words, we find that for **BBQ** the most accurate models are precisely those that are most concerning for social biases in ambiguous contexts, though the trends in disambiguated contexts are less clear.

## Links

- Topic: [Bias and stereotypes](/topics/bias-and-stereotypes.md)
- Topic: [Code generation](/topics/code-generation.md)
- Topic: [Codex](/topics/codex.md)
- Topic: [Hallucination](/topics/hallucination.md)
- Topic: [HumanEval](/topics/humaneval.md)
- Topic: [InstructGPT](/topics/instructgpt.md)
- Topic: [Mathematical reasoning](/topics/mathematical-reasoning.md)
- Topic: [Misuse and disinformation](/topics/misuse-and-disinformation.md)
- Topic: [Privacy and security](/topics/privacy.md)
- Topic: [TruthfulQA](/topics/truthfulqa.md)
- Previous part: [1.2 Empirical findings (part 2)](/papers/helm/1-2-empirical-findings-part-2.md)
- Continues in: [1.2 Empirical findings (part 4)](/papers/helm/1-2-empirical-findings-part-4.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
