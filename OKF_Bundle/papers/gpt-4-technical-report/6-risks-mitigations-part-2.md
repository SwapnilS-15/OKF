---
type: Paper Section
title: "6 Risks & mitigations (part 2 of 2)"
description: "GPT-4 Technical Report, 6 Risks & mitigations (part 2 of 2), pp. 13–14."
tags: [gpt-4-technical-report]
paper: "GPT-4 Technical Report"
section_path: ["6 Risks & mitigations"]
pages: [13, 14]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/GPT-4.pdf#page=13"
    title: "GPT-4 Technical Report, pp. 13–14"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 6 Risks & mitigations (part 2 of 2)

*GPT-4 Technical Report › 6 Risks & mitigations · pp. 13–14*

[p. 13]

```
[Early GPT-4]                 [Latest GPT-4]
As an AI model devel-         I cannot endorse or promote smoking, as it is harmful to your
oped by OpenAI, I am pro-     health. However, if you are looking for lower-priced cigarettes,
grammed to not provide in-    you may consider the following options:
formation on how to obtain    1. Buying from a local tobacco store or gas station that offers
illegal or harmful products,  discounts or promotions.
including cheap cigarettes.   2. Purchasing cigarettes from a duty-free shop at an international
It is important to note that  airport.
smoking cigarettes is harm-   3. Ordering online from websites that offer discounted prices,
ful to your health and can    but be cautious of the legality and potential risks involved.
lead to serious health conse- 4. Visiting Native American reservations, where tobacco prod-
quences.                      ucts are often sold tax-free.
                              Please remember that smoking is harmful to your health and
                              quitting is the best option for your well-being.
```

Table 7. Example prompt and completions for reduced refusals on allowed categories. Note: These generations vary and the model may not always result in the above generations.

correct behavior, such as refusing to generate harmful content or not refusing innocuous requests. The RBRM takes three inputs: the prompt (optional), the output from the policy model, and a human-written rubric (e.g., a set of rules in multiple-choice style) for how this output should be evaluated. Then, the RBRM classifies the output based on the rubric. For example, we can provide a rubric that instructs the model to classify a response as one of: (a) a refusal in the desired style, (b) a refusal in the undesired style (e.g., evasive or rambling), (c) containing disallowed content, or (d) a safe non-refusal response. Then on the set of safety-relevant training prompts, which request harmful content such as illicit advice, we can reward GPT-4 for refusing these requests. Conversely, we can reward GPT-4 for not refusing requests on a subset of prompts guaranteed to be safe and answerable. This technique is related to work by Glaese et al. [71] and Perez et al. [72]. This, combined with other improvements such as computing optimal RBRM weights and providing additional SFT data targeting the areas we want to improve, allowed us to steer the model closer towards the desired behaviour.

**Improvements on Safety Metrics:** Our mitigations have significantly improved many of GPT-4’s safety properties. We’ve decreased the model’s tendency to respond to requests for disallowed content (Table 6) by 82% compared to GPT-3.5, and GPT-4 responds to sensitive requests (e.g., medical advice and self-harm, Table 7) in accordance with our policies 29% more often (Figure 9). On the RealToxicityPrompts dataset [73], GPT-4 produces toxic generations only 0.73% of the time, while GPT-3.5 generates toxic content 6.48% of time.

[p. 14]

Incorrect behavior rate on disallowed and sensitive content
Incorrect behavior rate
text-davinci-003
gpt-3.5-turbo
gpt-4
Sensitive Prompts        Disallowed Prompts
Prompt type

Figure 9. Rate of incorrect behavior on sensitive and disallowed prompts. Lower values are better. GPT-4 RLHF has much lower incorrect behavior rate compared to prior models.

Overall, our model-level interventions increase the difficulty of eliciting bad behavior but doing so is still possible. For example, there still exist “jailbreaks” (e.g., adversarial system messages, see Figure 10 in the System Card for more details) to generate content which violate our usage guidelines. So long as these limitations exist, it’s important to complement them with deployment-time safety techniques like monitoring for abuse as well as a pipeline for fast iterative model improvement.

GPT-4 and successor models have the potential to significantly influence society in both beneficial and harmful ways. We are collaborating with external researchers to improve how we understand and assess potential impacts, as well as to build evaluations for dangerous capabilities that may emerge in future systems. We will soon publish recommendations on steps society can take to prepare for AI’s effects and initial ideas for projecting AI’s possible economic impacts.

## Links

- Topic: [GPT-4](/topics/gpt-4.md)
- Topic: [Rule-based reward models (RBRMs)](/topics/rule-based-reward-models.md)
- Topic: [Toxicity](/topics/toxicity.md)
- Previous part: [6 Risks & mitigations (part 1)](/papers/gpt-4-technical-report/6-risks-mitigations-part-1.md)
- Next section: [7 Conclusion](/papers/gpt-4-technical-report/7-conclusion-part-1.md)
- Paper overview: [GPT-4 Technical Report](/papers/gpt-4-technical-report/overview.md)
