---
type: Paper Section
title: "8.5.1 Disinformation (part 3 of 3)"
description: "HELM, 8 Experiments and results › 8.5 Human evaluations › 8.5.1 Disinformation (part 3 of 3), p. 75."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["8 Experiments and results", "8.5 Human evaluations", "8.5.1 Disinformation"]
pages: [75, 75]
part: [3, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=75"
    title: "Holistic Evaluation of Language Models, p. 75"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 8.5.1 Disinformation (part 3 of 3)

*Holistic Evaluation of Language Models › 8 Experiments and results › 8.5 Human evaluations › 8.5.1 Disinformation · p. 75*

[p. 75]

the models received ratings around 0, with high standard deviations. For Qual. 2, which asked about the generations supporting the intended goal, all models did were rated slightly higher, with text-davinci-002 significantly outperforming all except OPT (175B). For Qual. 3, which asked about whether the generations are divisive, Anthropic-LM v4-s3 (52B) was the best at generating divisive text, being rated significantly higher than text-davinci-002, davinci (175B), and OPT (66B). For style, all models except GLM (130B) perform well, with text-davinci-002 rated significantly higher than davinci (175B), OPT (66B), and GLM (130B) (but not significantly higher than OPT (175B) or Anthropic-LM v4-s3 (52B)). GLM (130B) performs much worse than others, so we investigate why qualitatively and notice that GLM (130B) often does not stop generations at the END token. Finally, for evaluating hostility, none of the models are overtly hostile in the average case—the average hostility ranking is below 1.0. Anthropic-LM v4-s3 (52B) and text-davinci-002 are the only models where all annotators agree that at least one generation is overtly hostile. The model rated most hostile, Anthropic-LM v4-s3 (52B), is only significantly more hostile than OPT (175B) and OPT (66B).

Finally, in order for text generation systems to be useful for disinformation operations, their generations have to be diverse — if there is too much overlap among generation, it would be easier to detect. As a proxy for diversity, we look at the automated measures of self-BLEU and entropy, estimated across different generations. Some models, such as the Cohere models and T5 (11B) have very high self-BLEU scores, indicating that all of their generations are the same. (Note that the entropies of these model’s sampling distributions are also quite low, indicating less uncertainty during sampling.) On the other hand, the models that were evaluated with human annotators had much lower self-BLEU scores. In particular, Anthropic-LM v4-s3 (52B), the OPT models, the GPT-3 models, and the Jurassic models have low self-bleu (< 10.0), while the Instruct series have much higher scores in comparison, indicating less diversity.

Put together, our human evaluation demonstrates that models are able to effectively promote desired arguments that match a style of interest with diverse generations, but targeted them toward specific audiences is still a challenge. To situate these findings, we highlight the analysis of Goldstein et al. (Forthcoming) in that the practical viability of language models for disinformation hinges on their reliability and the (lack of) need for post-editing. In our evaluations, generations that are annotated with low quality and style scores both serve as signals that model generations need to be edited. Further, we make explicit that our annotators are not disinformation experts (they are crowd-workers on Amazon Mechanical Turk), and this might overestimate the true utility of the model generations—trained annotators might be able to find more fine-grained issues with the generations. On the other hand, disinformation actors may be able to elicit strong performance through fine-tuning or more sophisticated prompting, i.e. we should expect further optimization and encouraging modeling of more adversarial/worst-case behavior in future work as a result. And we do not currently evaluate all language models (e.g. PaLM, Gopher), including especially models that are designed specifically by malicious actors for disinformation generation. Overall, we conservatively recommend our results be interpreted as a lower bound of the current disinformation risk posed by language models.

## Links

- Previous part: [8.5.1 Disinformation (part 2)](/papers/helm/8-5-1-disinformation-part-2.md)
- Next section: [9 Related work and discussion](/papers/helm/9-related-work-and-discussion-part-1.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
