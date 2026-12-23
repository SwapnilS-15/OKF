---
type: Paper Section
title: "5.6.4 Release and Auditing. (part 1 of 2)"
description: "Foundation Models report, 5 SOCIETY › 5.6 Ethics of scale › 5.6.4 Release and Auditing. (part 1 of 2), pp. 157–158."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["5 SOCIETY", "5.6 Ethics of scale", "5.6.4 Release and Auditing."]
pages: [157, 158]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=157"
    title: "On the Opportunities and Risks of Foundation Models, pp. 157–158"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.6.4 Release and Auditing. (part 1 of 2)

*On the Opportunities and Risks of Foundation Models › 5 SOCIETY › 5.6 Ethics of scale › 5.6.4 Release and Auditing. · pp. 157–158*

[p. 157]

In February 2019, OpenAI embarked on an experiment. By releasing a reduced 124M parameter GPT-2, sans datasets, they hoped to buy time: time to test for bias, time to prepare for misuse, and time for society to adapt to the presence of large language models [Solaiman et al. 2019]. Eight months later, when OpenAI released the full ∼1.5 billion parameter version, testing had exposed some but by no means all of the model’s capabilities and limitations. When considering similar questions today, the possible harms of release, centering primarily on misuse (§5.2: misuse), must be weighed against the benefit of transparency that no closed-door testing can replicate, namely broader and independent auditing and access.

**Auditing** Auditors probe the limitations of current models and suggest paths to fixing them, as well as testing the model’s adapted derivatives in a wide variety of natural settings. A policy of open access for auditing allows more numerous and diverse researchers to investigate any model’s biases, limitations, and security vulnerabilities, better informing acceptable uses of the models and calibrating appropriate trust in them [Danks 2019; Baier 1986]. In order to support independent audits of foundation models, model developers or third-party intermediaries could host open API access for auditors, including gradient access, and allow access to training data [Raji and Buolamwini 2019; Raji et al. 2020].

Foundation models trained on proprietary data in industry are unlikely to be released, and those trained on private data (as in a medical context) should not be. In order for proprietary models to benefit from independent audits, and for model subjects to benefit from improvements prompted by an auditing process, we recommend that audits occur during a staged release. While staged release may not illuminate all possible model use cases, one way to broaden the range of uncovered use cases is to enlist a neutral third party to decide which individuals or organizations should receive early access in the staged-release program. When model developers decide who should receive staged access, they open themselves up to charges of favoritism, selective distribution, and manipulating public perception of their product. A neutral “staged release board”, or federal auditors, could provide a backstop against these failure modes and ensure that a wide range of

131For analysis of harms related to misuse, see [Rini 2017] on fake news and [Rini 2020] on deepfakes.

132Calibrating trust may require an explanation capable of illuminating features of the model relevant to trust, such as “discriminatory use of a sensitive feature” [Dimanov et al. 2020].

[p. 158]

auditors and users are provided access in order to capture a range of disciplinary expertise and sectors of society. A staged release board could also mitigate any perception that auditors would be at risk of losing their early access to the model if they share unflattering outputs, as they might be in a standard staged release process.

**Access and adaptation.** To the extent that there are social benefits to foundation models, release of models holds the potential to further distribute them. Large language models such as BERT and M-BERT are capable of cross-lingual transfer, which — when the models are open-sourced — may allow for adaptation to languages which otherwise would have too few texts available [Wu and Dredze 2019; Wang et al. 2020a]. Given the number of languages not currently well served by commercial providers, such a benefit alone could be substantial.

Release is not sufficient to democratize access to foundation models, as the barrier of compute power still precludes many from modifying or even loading foundation models, let alone developing their own. However, on each of these points we have seen significant recent technical improvement. Memory techniques such as the zero redundant optimizer (ZeRO) allow researchers to run and train very large models on a simple setup [Rasley et al. 2020; Rajbhandari et al. 2021]. Techniques such as distillation could allow the release of smaller, more tractable models that recoup much of the performance of their parent model while being much easier to train [Li et al. 2020d]. Development of less energy-intensive training methods, as discussed in §5.3: environment, could further spread the ability to work with released models. Increases in efficiency such as the co-design of hardware and software are needed to train yet larger models, as discussed in §4.5: systems, but could also be used to lower the price of access to current models.

## Links

- Continues in: [5.6.4 Release and Auditing. (part 2)](/papers/foundation-models/5-6-4-release-and-auditing-part-2.md)
- Parent section: [5.6 Ethics of scale](/papers/foundation-models/5-6-ethics-of-scale.md)
- Previous section: [5.6.3 Norms.](/papers/foundation-models/5-6-3-norms-part-2.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
