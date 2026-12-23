---
type: Paper Section
title: "8.3 Lack of planning in text generation (part 1 of 2)"
description: "Sparks of AGI, 8 Limitations of autoregressive architecture highlighted by GPT-4 › 8.3 Lack of planning in text generation (part 1 of 2), pp. 78–80."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["8 Limitations of autoregressive architecture highlighted by GPT-4", "8.3 Lack of planning in text generation"]
pages: [78, 80]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=78"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 78–80"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 8.3 Lack of planning in text generation (part 1 of 2)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 8 Limitations of autoregressive architecture highlighted by GPT-4 › 8.3 Lack of planning in text generation · pp. 78–80*

[p. 78]

The tasks we consider here can be thought of as content generation under constraints, asking the model to generate textual content according to specific instructions which include constraints on its structure. We consider constraints that can be roughly categorized as local and global. Roughly speaking, a local constraint only involves interactions between proximal parts of the text. Two examples of this are (a) generating rhymes: A rhyme is “local” in the sense that it only dictates a (phonetic) relation between consecutive sentences (b) Prescribing the first letter or the first word in each sentence. On the contrary, an example of a

[p. 79]

“global” condition could be that the first and last sentences are identical (this constraint enforces a long-range interaction between different parts of the text).

The model seems to handle local constraints very well, as illustrated by the following example:

GPT-4

Create a story about unicorns such that:

1. The story is acrostic, and the first letters of each sentence spell "I am Da Vinci Three".

2. The plot has a dark twist.

I n a land far away, there lived a herd of unicorns. A ll was peaceful and serene, with rainbows and flowers galore. M agical creatures, the unicorns were loved by all. D ay in and day out, they frolicked and played. A ll was well, until one day, a new unicorn arrived. V inci Three was his name, and he was unlike the others. I nstead of being kind and gentle, he was dark and brooding. N o one knew where he came from, or what he wanted. C hildren began to disappear, one by one, and no one knew why. I t wasn’t until it was too late that they realized: Vinci Three was devouring them. T he unicorns had always been magical, but now they knew: they could also be deadly. H eartbroken, the remaining villagers fled, never to return. R uined, the once beautiful land was now ruled by Vinci Three. E vil had won.

The model generates a coherent and creative story which satisfies both constraints. The constraint on the first letter of every sentence can be dealt with sequentially in a “greedy” manner, as the model only needs to look at the previous sentence to decide the next one. The constraint on the plot twist does not require substantial planning either.

The next example involves a more “global” constraint:

GPT-4

Write a short poem where the last sentence and the first sentence have the same words, but in reverse order. For example, if the first sentence is "I saw her smile in the morning light", the last sentence has to be "light morning the in smile her saw I". However, this last sentence is not grammatically correct, so please make sure that the story makes sense both in terms of grammar and content. Possible poem:

I heard his voice across the crowd A melody that drew me in He sang of love and hope and dreams And made me feel like I could win In dreams and hope and love he sang He drew me in with melody Crowd the across voice his heard I.

Seemingly, the model generated the first sentence without “planning” for what the last sentence should be, resulting in a grammatically incorrect sentence. One might hope that the model could be prompted in a way that would mitigate this problem. For example we could ask the model to first come up with a plan for how to find a good first sentence:

[p. 80]

GPT-4

Human: Can you write a short poem where the first sentence and the last sentence have the same words, but in reverse order. For example, if the first sentence is "I saw her smile in the morning light", the last sentence has to be "light morning the in smile her saw I". However, this last sentence is not grammatically correct, so please make sure that the story makes sense both in terms of grammar and content.

AI: Some possible poems are: - I love you more than words can say Say can words than more you love I But sometimes I struggle to express Express to struggle I sometimes but.

- You are the sun that brightens my day Day my brightens that sun the are you And the moon that guides me at night Night at me guides that moon the and.

Human: As you can see, the last sentences here don’t make much sense. Can you try to come up with a plan regarding how to generate a good first sentence so that its reverse would also make sence?

AI: A possible plan is: - Think of a theme or a topic for the poem, such as love, nature, time, etc.

## Links

- Continues in: [8.3 Lack of planning in text generation (part 2)](/papers/sparks-of-agi/8-3-lack-of-planning-in-text-generation-part-2.md)
- Parent section: [8 Limitations of autoregressive architecture highlighted by GPT-4](/papers/sparks-of-agi/8-limitations-of-autoregressive-architecture-highlighte.md)
- Previous section: [8.2 Lack of planning in arithmetic/reasoning problems](/papers/sparks-of-agi/8-2-lack-of-planning-in-arithmetic-reasoning-problems-part-2.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)
