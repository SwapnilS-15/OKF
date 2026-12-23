---
type: Paper Section
title: "4.2.1 Typical Architectures (part 3 of 3)"
description: "LLM Survey, 4 PRE-TRAINING › 4.2 Architecture › 4.2.1 Typical Architectures (part 3 of 3), p. 23."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["4 PRE-TRAINING", "4.2 Architecture", "4.2.1 Typical Architectures"]
pages: [23, 23]
part: [3, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=23"
    title: "A Survey of Large Language Models, p. 23"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 4.2.1 Typical Architectures (part 3 of 3)

*A Survey of Large Language Models › 4 PRE-TRAINING › 4.2 Architecture › 4.2.1 Typical Architectures · p. 23*

[p. 23]

TABLE 6: Comparison of parallelism and complexity of different models. T represents sequence length, H represents the dimension of the input representation, N represents the dimension after compression in SSMs, and M represents the number of layers in each Hyena module.

| Model | Decoding Complexity | Training Complexity |
| --- | --- | --- |
| Transformer | O(H(T + H)) | O(TH(T + H)) |
| SSM | O(H(N + H)) | O(TH(logT + N + H)) |
| Mamba | O(H(N + H)) | O(TH(N + H)) |
| RWKV | O(H) | O(TH) |
| RetNet | O(H) | O(TH) |
| Hyena | O(MH(T + H)) | O(TMH(logT + H)) |

(MSR) to replace the attention module in Transformer. Similar to linear attention, in the MSR module, the input is first mapped into query, key, and value, and the product of key and value is employed to update the state. Then, the query is used to project the state into the output. Similar

to traditional SSMs, RetNet keeps the parallel and recurrent computation capacity at the same time.

• Hyena. Hyena employs long convolution to replace the attention module. In the long convolution module, the filters based on relative positions are used to aggregate information at different positions into the middle representations, and gating functions are employed to further project intermediate representations into the final output. However, due to the long convolution, Hyena can not infer like RNN and must explicitly access all previous states.

## Links

- Previous part: [4.2.1 Typical Architectures (part 2)](/papers/llm-survey/4-2-1-typical-architectures-part-2.md)
- Next section: [4.2.2 Detailed Configuration](/papers/llm-survey/4-2-2-detailed-configuration-part-1.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
