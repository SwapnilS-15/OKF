---
type: Concept
title: Artificial general intelligence (AGI)
description: AI systems with broad, human-level-or-better intelligence across domains (reasoning, planning, learning from experience), as opposed to narrow task-specific AI.
tags: [concept, agi, intelligence]
aliases: [AGI, general intelligence, artificial general intelligence]
status: draft
generated: {by: "claude/claude-opus-5-5", at: "2026-10-11T15:23:14Z"}
sources:
  - id: s1
    resource: "/papers/sparks-of-agi/1-introduction-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 1 Introduction (part 1 of 3) (p. 4)"
  - id: s2
    resource: "/papers/sparks-of-agi/abstract.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: Abstract (p. 1)"
  - id: s3
    resource: "/papers/sparks-of-agi/10-1-definitions-of-intelligence-ai-and-agi.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 10.1 Definitions of intelligence, AI, and AGI (pp. 92–93)"
  - id: s4
    resource: "/papers/sparks-of-agi/10-2-on-the-path-to-more-general-artificial-intelligenc-part-1.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 10.2 On the path to more general artificial intelligence (part 1 of 2) (p. 93)"
  - id: s5
    resource: "/papers/sparks-of-agi/10-3-what-is-actually-happening.md"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4: 10.3 What is actually happening? (pp. 94–95)"
  - id: s6
    resource: "/papers/gpt-4-technical-report/system-card/2-13-overreliance.md"
    title: "GPT-4 Technical Report: 2.13 Overreliance (pp. 59–60)"
---

# Artificial general intelligence (AGI)

## Summary

The phrase "artificial general intelligence" was popularized in the early 2000s to describe the move from "narrow AI" to broader intelligence. [Sparks of AGI](/papers/sparks-of-agi/overview.md) uses AGI for "systems that demonstrate broad capabilities of intelligence, including reasoning, planning, and the ability to learn from experience, and with these capabilities at or above human-level" ([1 Introduction](/papers/sparks-of-agi/1-introduction-part-1.md), p. 4). On that definition, the authors argue an early GPT-4 is "an early (yet still incomplete) version" of AGI ([Abstract](/papers/sparks-of-agi/abstract.md), p. 1).

## What the papers say

### Sparks of AGI
- **The claim and its limits:** progress towards AGI does not mean GPT-4 is perfect, can do anything a human can, or has inner motivation and goals ([1 Introduction](/papers/sparks-of-agi/1-introduction-part-1.md), p. 4).
- **Other definitions discussed** ([10.1 Definitions of intelligence, AI, and AGI](/papers/sparks-of-agi/10-1-definitions-of-intelligence-ai-and-agi.md), p. 92):
  - Legg and Hutter, goal-oriented: an agent's ability to achieve goals in a wide range of environments. Criticized because it leaves out passive "oracle"-style systems and assumes universality.
  - Chollet: intelligence as skill-acquisition efficiency, which stresses learning from experience, a key weakness of LLMs.
  - "A system that can do anything a human can do": problematic because no single human standard exists, and it is anthropocentric.
- **What is still missing for more general intelligence:** confidence calibration, long-term memory, continual learning, personalization, planning and conceptual leaps, transparency and consistency, cognitive fallacies, and sensitivity to inputs. The authors suggest a possible new paradigm beyond next-word prediction ([10.2 On the path to more general AI](/papers/sparks-of-agi/10-2-on-the-path-to-more-general-artificial-intelligenc-part-1.md), pp. 93–94).
- **Why it works is unknown:** the study is "entirely phenomenological". Why simple components (gradient descent, large Transformers, lots of data) produce general intelligence is an open question tied to [emergence](/topics/emergent-abilities.md) ([10.3 What is actually happening?](/papers/sparks-of-agi/10-3-what-is-actually-happening.md), pp. 94–95).

### GPT-4 System Card
- Quotes OpenAI's Charter on avoiding a competitive race in late-stage AGI development, in the context of acceleration risk ([2.13 Overreliance](/papers/gpt-4-technical-report/system-card/2-13-overreliance.md), p. 59, footnote).

## Related topics
- [GPT-4](/topics/gpt-4.md)
- [Planning limitations of autoregressive models](/topics/planning-limitations-of-autoregressive-models.md)
- [Theory of mind](/topics/theory-of-mind.md)
- [Emergent abilities](/topics/emergent-abilities.md)
