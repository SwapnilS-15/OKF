---
type: Paper Section
title: "J.3 Decoding parameters"
description: "HELM, J Adaptation › J.3 Decoding parameters, pp. 161–162."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["J Adaptation", "J.3 Decoding parameters"]
pages: [161, 162]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=161"
    title: "Holistic Evaluation of Language Models, pp. 161–162"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# J.3 Decoding parameters

*Holistic Evaluation of Language Models › J Adaptation › J.3 Decoding parameters · pp. 161–162*

[p. 161]

Once the test instance (§J.1: prompting-test) and broader prompt (§J.2: prompting-remainder) are specified, the decoding parameters must also be specified to generate the model completion. These parameters are the temperature, stop condition (i.e. max tokens and stop sequences), and number of completions.

**Temperature.** The temperature modulates the distribution over next words used to decode text from the model: a temperature of 0 corresponds to selecting the argmax, of 1 corresponds to sampling from the distribution, and of ∞ corresponds to sampling from the uniform distribution. In recent years, alternative methods for decoding that post-process the model’s distribution have been popularized like top-k sampling and nucleus sampling (Holtzman et al., 2020). Empirically, these methods generally improve the quality of model generations when models generate longer sequences.

In this work, since several of the models only support temperature-based sampling, as opposed to other sampling methods, we restricted ourselves to temperature-scaling during the sample process. Consequently, for all scenarios where the ideal model behavior is to generate a very short sequence that should match the correct reference, we set the temperature to be zero as we desire the argmax under the model’s distribution. For the longer-form generation scenarios such as text summarization, we either follow prior work or specify a process by which we arrived at the temperature we used.

118This is unnecessary for language modeling as the model by default produces a probability, which is the required behavior.

119https://github.com/bigscience-workshop/promptsource

120Note that it is possible to implement nucleus sampling post hoc even when a model provider does not natively support this, but this leads to a prohibitive increase in the number of tokens needed to query the model.

[p. 162]

**Stop Condition.** Beyond the context window as a fundamental limit to the number of tokens a particular model can generate, we specify additional stop conditions to terminate decoding. The stop sequence(s) is a sequence of tokens that, if encountered during decoding, terminate the completion. Alternatively, max tokens is an absolute threshold on the number of tokens in the completion. In general, since we specify adaptation in a model-agnostic (and, hence, tokenizer-agnostic) fashion, we prefer to use stop sequence(s) as the (primary) stop condition to not make assumptions on the tokenizer (e.g. if model A uses a character-level tokenizer and model B uses a subword-level tokenizer, setting the same number of max tokens for both as the primary stop condition likely will lead to an unfair comparison). Since we provide in-context examples that we separate using a newline character, we generally set the stop sequence to be the newline character “\n”. We find that across most instances and scenarios, model generation for all models terminates due to this condition. As a fail-safe to avoid the model generating an excessive number of tokens in the completion, we additionally set max tokens for each scenario based on the longest reference’s length for that scenario.

**Number of outputs.** For a given prompt, since the model’s completion involves sampling, there is randomness involved in determining the specific completion decoded for each instance. For most scenarios, since we are decoding the argmax through low temperature decoding, this is not a significant factor. However, for a few scenarios where we want to study the distribution of outputs for a given prompt, we sample multiple outputs per input. When relevant, we note this, though by default the number of outputs we sample per input is 1 (or 0 for language modeling as no output is generated).

## Links

- Parent section: [J Adaptation](/papers/helm/j-adaptation.md)
- Previous section: [J.2 Formatting the remainder of the prompt](/papers/helm/j-2-formatting-the-remainder-of-the-prompt.md)
- Next section: [J.4 Adaptation methods](/papers/helm/j-4-adaptation-methods.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
