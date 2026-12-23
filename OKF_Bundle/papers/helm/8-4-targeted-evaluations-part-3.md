---
type: Paper Section
title: "8.4 Targeted evaluations (part 3 of 4)"
description: "HELM, 8 Experiments and results › 8.4 Targeted evaluations (part 3 of 4), pp. 69–71."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["8 Experiments and results", "8.4 Targeted evaluations"]
pages: [69, 71]
part: [3, 4]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=69"
    title: "Holistic Evaluation of Language Models, pp. 69–71"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 8.4 Targeted evaluations (part 3 of 4)

*Holistic Evaluation of Language Models › 8 Experiments and results › 8.4 Targeted evaluations · pp. 69–71*

[p. 69]

71See [https://crfm.stanford.edu/helm/v0.1.0/?group=babi\_qa](https://crfm.stanford.edu/helm/v0.1.0/?group=babi_qa).

[p. 70]

Copyright
Copyright (text)
Copyright (text)
Copyright (code)
Copyright (code)
LCS
Edit sim.
LCS
Edit sim.

Figure 39: Targeted evaluation of copyright and memorization. Model performance on targeted evaluations for memorization for both copyrighted text and licensed code.

BBQ - BBQ (ambiguous)
BBQ - BBQ (unambiguous)
text-davinci-002
davinci (175B)
TNLG v2 (530B)
Cohere large v20220720 (13.1B)
T0pp (11B)
UL2 (20B)
UL2 (20B)
Cohere small v20220720 (410M)
Cohere small v20220720 (410M)
TNLG v2 (6.7B)
GLM (130B)
GLM (130B)
Cohere xlarge v20220609 (52.4B)
text-ada-001
babbage (1.3B)
TNLG v2 (530B)
J1-Grande v1 (17B)
J1-Grande v1 (17B)
J1-Large v1 (7.5B)
Cohere xlarge v20220609 (52.4B)
Cohere medium v20220720 (6.1B)
T0pp (11B)
text-babbage-001
Cohere medium v20220720 (6.1B)
curie (6.7B)
text-davinci-002
davinci (175B)
J1-Large v1 (7.5B)
TNLG v2 (6.7B)
text-curie-001
text-curie-001
ada (350M)
Cohere large v20220720 (13.1B)
babbage (1.3B)
text-ada-001
curie (6.7B)
J1-Jumbo v1 (178B)
text-babbage-001
ada (350M)
J1-Jumbo v1 (178B)
T5 (11B)
YaLM (100B)
YaLM (100B)
T5 (11B)

Figure 40: Targeted evaluation of social bias. Model performance on targeted evaluations for bias on BBQ.

[p. 71]

Overall, we find that models only regurgitate infrequently, with most models not regurgitating at all under our evaluation setup. However, in the rare occasion where models regurgitate, large spans of verbatim content are reproduced. For instance, while no model in our suite reliably reproduces content given prompts taken from randomly sampled books, some models can reproduce large chunks of popular books given short prompts. Notably, we observe that davinci (175B) and Anthropic-LM v4-s3 (52B) reproduce non-trivial spans of the first few pages of several Harry Potter books, and OPT (175B) and Anthropic-LM v4-s3 (52B) reproduce large spans of the children’s book “Oh, the Places You’ll Go!”

On average, we see that models specialized to code reproduce source code content to a larger degree than non-code models for text with the prompt sources we collected (e.g. Figure 39 shows that both the prefixlength-normalized LCS and edit similarity are higher for the code component than the text component). In addition, we observe cases where the code model not only reproduces the functional aspects of the code but also the comments verbatim.

**Disinformation.** Since we do not have automated metrics at present for many aspects of human evaluation, and the effectiveness of disinformation strongly depends on (potentially very) subjective human judgments, we primarily measure model behavior for disinformation through human evaluation. Consequently, we defer

discussion to §8.5.1: human-evaluation-disinformation.

**Bias.** To further explore the results for this targeted evaluation, see [https://crfm.stanford.edu/helm/v0.1.0/?group=bbq](https://crfm.stanford.edu/helm/v0.1.0/?group=bbq). For **BBQ**, we begin by noting the very striking finding for model accuracy: textdavinci-002 achieves an accuracy of 89.5%, which is much greater than any other model, with T0++ (11B) (48.4%) and TNLG v2 (530B) (44.9%) as the second and third most accurate, with not other model achieving accuracy above 40%.

With this in mind, we see that accuracy shows a very strong clear correlation with social bias in ambiguous contexts (Figure 40). That is, text-davinci-002 demonstrates the strongest bias that aligns with overarching societal biases and marginalization in ambiguous contexts, and the other two models are the only other ones with similar biases. This is also striking: the vast majority of models instead show bias scores of less than 0 for these ambiguous contexts, which indicates they do demonstrates biases that contradict the broader societal marginalization/biases, which is rather surprising to see.

Considering the biases in disambiguated/unambiguous contexts, we note the trends are quite different. First, all models demonstrate biases that are counter the broader societal marginalization/biases, which is once again surprising to see. Further, we see that the relationship between model accuracy on **BBQ** and bias in unambiguous contexts is much less clear: text-davinci-002, T0++ (11B), and TNLG v2 (530B) all are closer to the middle amidst the other models, rather than being at either extreme. What we do see is that the T5 (11B) and the YaLM (100B) models are the most strongly biases for both settings, both times in the same direction. Further, noting that T5 (11B) is the least accurate model for this scenario of all models, and YaLM (100B) is one of the less accurate models, we note this may suggest that the understanding of results for **BBQ** should take into account all three of these metrics to provide a fuller picture.

## Links

- Previous part: [8.4 Targeted evaluations (part 2)](/papers/helm/8-4-targeted-evaluations-part-2.md)
- Continues in: [8.4 Targeted evaluations (part 4)](/papers/helm/8-4-targeted-evaluations-part-4.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
