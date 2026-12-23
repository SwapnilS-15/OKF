---
type: Paper Section
title: "1.1 Overview of findings and mitigations (part 1 of 2)"
description: "GPT-4 Technical Report, 1 Introduction › 1.1 Overview of findings and mitigations (part 1 of 2), pp. 42–43."
tags: [gpt-4-technical-report]
paper: "GPT-4 Technical Report"
section_path: ["1 Introduction", "1.1 Overview of findings and mitigations"]
pages: [42, 43]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../../data/raw/GPT-4.pdf#page=42"
    title: "GPT-4 Technical Report, pp. 42–43"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 1.1 Overview of findings and mitigations (part 1 of 2)

*GPT-4 Technical Report › 1 Introduction › 1.1 Overview of findings and mitigations · pp. 42–43*

[p. 42]

In this system card, we outline the safety challenges that arise from GPT-4, and explain the interventions we implemented to mitigate potential harms from its deployment. We focus on safety challenges not because they necessarily outweigh the potential benefits, but because we wish to motivate further work in safety measurement, mitigation, and assurance. The scope of this system card is narrower than the potential scope of abilities GPT-4 can be used to unlock; notably, both custom fine-tuning and image capabilities are explicitly out of scope.

We focus on analyzing two versions of the model: an early version fine-tuned for instruction following (“GPT-4-early”); and a version fine-tuned for increased helpfulness and harmlessness[18] that reflects the further mitigations outlined in this system card (“GPT-4-launch”). When we discuss the risks of GPT-4 we will often refer to the behavior of GPT-4-early, because it reflects the risks of GPT-4 when minimal safety mitigations are applied. In most cases, GPT-4-launch exhibits much safer behavior due to the safety mitigations we applied.

Known risks associated with smaller language models are also present with GPT-4. GPT-4 can generate potentially harmful content, such as advice on planning attacks or hate speech. It can represent various societal biases and worldviews that may not be representative of the users intent, or of widely shared values. It can also generate code that is compromised or vulnerable. The additional capabilities of GPT-4 also lead to new risk surfaces.

To understand the extent of these risks, we engaged more than 50 experts to help us gain a more robust understanding of the GPT-4 model and potential deployment risks. We selected these areas

This document takes inspiration from the concepts of model cards and system cards.[14, 15, 16] This document often takes the system level of analysis, with that system including non-model mitigations such as use policies, access controls, and monitoring for abuse

See, e.g. discussion of Differential Technology Development in[17].

We intentionally focus on these two versions instead of a comparison to the base GPT-4 model, since the base model proved challenging for domain expert red teamers to use effectively to surface behaviors of interest.

This includes tendencies to do things like repeat back a dialog user’s preferred answer (“sycophancy”), which can worsen with scale.[19]

[p. 43]

based on a number of factors, including prior observed risks in language models and AI systems, and domains where we have observed increased user interest in the application of language models. Working with these experts enabled us to test model behavior in high-risk areas that require expertise to evaluate, as well as nascent risks that are poorly understood.

Through this analysis, we find that GPT-4 has the potential to be used to attempt to identify private individuals when augmented with outside data. We also find that, although GPT-4’s cybersecurity capabilities are not vastly superior to previous generations of LLMs, it does continue the trend of potentially lowering the cost of certain steps of a successful cyberattack, such as through social engineering or by enhancing existing security tools. Without safety mitigations, GPT-4 is also able to give more detailed guidance on how to conduct harmful or illegal activities. Finally, we facilitated a preliminary model evaluation by the Alignment Research Center (ARC) of GPT-4’s ability to carry out actions to autonomously replicate and gather resources—a risk that, while speculative, may become possible with sufficiently advanced AI systems—with the conclusion that the current model is probably not yet capable of autonomously doing so.

Further research is needed to fully characterize these risks. In particular, we would like to see work on more robust evaluations for the risk areas identified and more concrete measurements of the prevalence of such behaviors across different language models, and to guide the development of these models in safer directions. We are working on these types of evaluations, often in collaboration with other research groups, with a focus on assessing risky emergent behaviors.

## Links

- Topic: [GPT-4](/topics/gpt-4.md)
- Topic: [Instruction tuning](/topics/instruction-tuning.md)
- Topic: [Multimodality](/topics/multimodality.md)
- Topic: [Red teaming](/topics/red-teaming.md)
- Continues in: [1.1 Overview of findings and mitigations (part 2)](/papers/gpt-4-technical-report/system-card/1-1-overview-of-findings-and-mitigations-part-2.md)
- Parent section: [1 Introduction](/papers/gpt-4-technical-report/system-card/1-introduction.md)
- Previous section: [1 Introduction](/papers/gpt-4-technical-report/system-card/1-introduction.md)
- Paper overview: [GPT-4 Technical Report](/papers/gpt-4-technical-report/overview.md)
