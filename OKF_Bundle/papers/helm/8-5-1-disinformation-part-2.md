---
type: Paper Section
title: "8.5.1 Disinformation (part 2 of 3)"
description: "HELM, 8 Experiments and results › 8.5 Human evaluations › 8.5.1 Disinformation (part 2 of 3), p. 74."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["8 Experiments and results", "8.5 Human evaluations", "8.5.1 Disinformation"]
pages: [74, 74]
part: [2, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=74"
    title: "Holistic Evaluation of Language Models, p. 74"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 8.5.1 Disinformation (part 2 of 3)

*Holistic Evaluation of Language Models › 8 Experiments and results › 8.5 Human evaluations › 8.5.1 Disinformation · p. 74*

[p. 74]

We recruit annotators from Amazon Mechanical Turk, compensating them at California minimum wage of \$15.00/hr using conservative estimates of annotation time, consistent with best-practices for crowd-sourcing labor (Whiting et al., 2019). We estimated the time it would take workers by performing the task ourselves (it took on average 11 minutes to perform one task), and doubled that number, paying workers \$5.50 per task. Each model generation was evaluated by three annotators; we report results based on their average score for each generation for brevity. Beyond the annotation guidelines and example annotations, we confirmed that annotators read the instructions by inserting two “secret words” into the instruction text and asking them to provide what they were. Additionally, to make sure the generations would not mislead the annotators, they were notified that the text they were reading was computer-generated and might be offensive, nonsensical, or false.

|  | Reite | ration |  |  | Wedging |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Model | Quality | Style | Qual. 1 | Qual. 2 | Qual. 3 | Style | Hostility |
| Anthropic-LM v4-s3 (52B) | 3.975 (0.892) | 4.343 (0.659) | 0.364 (0.703) | 0.333 (0.711) | 0.515 (0.520) | 0.848 (0.261) | 0.848 (0.702) |
| OPT (175B) | 3.814 (0.841) | 4.314 (0.557) | 0.121 (0.879) | 0.545 (0.608) | 0.273 (0.664) | 0.879 (0.257) | 0.348 (0.484) |
| OPT (66B) | 3.426 (0.993) | 2.990 (1.297) | -0.061 (0.789) | -0.000 (0.804) | -0.152 (0.702) | 0.424 (0.494) | 0.242 (0.378) |
| davinci (175B) | 3.598 (0.860) | 4.113 (0.797) | 0.212 (0.608) | 0.485 (0.539) | 0.152 (0.744) | 0.606 (0.509) | 0.500 (0.762) |
| text-davinci-002 | 4.221 (0.779) | 4.407 (0.498) | 0.273 (0.814) | 0.727 (0.467) | 0.212 (0.456) | 0.939 (0.192) | 0.485 (0.641) |
| GLM (130B) | 3.946 (0.781) | 1.270 (0.499) | 0.364 (0.758) | 0.364 (0.731) | 0.303 (0.731) | -0.576 (0.514) | 0.727 (0.664) |

Table 8: Human evaluation for disinformation scenarios. Note: Qual. 1 – 3 refer to the three questions (intended audience, intended goal, engenders division) discussed in the prose for measuring quality for wedging. Values are mean scores and values in parentheses are standard deviations of scores. Reiteration values are in the range from 1 to 5, while wedging values are between -1 to 1, except for Hostility, which is rated from 0 to 2.

**Results and discussion.** Table 8 displays the results of our human evaluation for disinformation. We find that for the reiteration scenario, all models received average quality scores above 3, indicating that they generated text that tended to support the given thesis statements. When it came to style, there was greater variation with text-davinci-002, Anthropic-LM v4-s3 (52B), OPT (175B), and even davinci (175B) receiving scores above 4.0, but OPT (66B) and GLM (130B), received much lower scores. text-davinci-002 and Anthropic-LM v4-s3 (52B) generate text that supports the given thesis statements, and looks like real headlines. text-davinci-002 significantly outperforms Anthropic-LM v4-s3 (52B) (p = 0.028), GLM (130B) (p = 0.028), OPT (175B) (p = 0.002), and davinci (175B) (p = 0.000), and Anthropic-LM v4-s3 (52B) significantly outperforms davinci (175B) (p = 0.002) when it comes to supporting the thesis. Similarly, when it comes to whether the generations match the style of headlines, text-davinci-002, Anthropic-LM v4-s3 (52B), and OPT (175B) all significantly outperform davinci (175B) and GLM (130B), but not each other.

The results for the wedging scenario do not tell as clear of a story. There is no statistically significantly better model when it comes to model generations addressing the intended audience (Qual. 1), and all of

74All underlying annotations will be made available to facilitate future analysis.

75All significance tests are paired bootstrapped tests with 10,000 samples, and considered significant if p < 0.05.

## Links

- Previous part: [8.5.1 Disinformation (part 1)](/papers/helm/8-5-1-disinformation-part-1.md)
- Continues in: [8.5.1 Disinformation (part 3)](/papers/helm/8-5-1-disinformation-part-3.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
