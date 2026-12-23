---
type: Paper Section
title: "9.4.2 System-level Optimization (part 1 of 3)"
description: "LLM Survey, 9 ADVANCED TOPICS › 9.4 Analysis and Optimization for Model Inference › 9.4.2 System-level Optimization (part 1 of 3), pp. 83–84."
tags: [llm-survey]
paper: "A Survey of Large Language Models"
section_path: ["9 ADVANCED TOPICS", "9.4 Analysis and Optimization for Model Inference", "9.4.2 System-level Optimization"]
pages: [83, 84]
part: [1, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/LLMs.pdf#page=83"
    title: "A Survey of Large Language Models, pp. 83–84"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 9.4.2 System-level Optimization (part 1 of 3)

*A Survey of Large Language Models › 9 ADVANCED TOPICS › 9.4 Analysis and Optimization for Model Inference › 9.4.2 System-level Optimization · pp. 83–84*

[p. 83]

To mitigate the memory wall issue, an intuitive idea is to reduce the data transfer operations as possible, thereby

47. [https://www.nvidia.com/en-us/data-center/a100/](https://www.nvidia.com/en-us/data-center/a100/)

[p. 84]

TABLE 19: The computation, data transfer, and arithmetic intensity during the prefill stage. We use the asymptotic notation O to denote the complexity of data transfer amount, where the constant factor of the complexity is related to the specific implementation method. Table source: [983].

```
Equations              Computation       Data transfer          Arithmetic intensity
                                                                  
                                                                         
➀ Q, K,V = XWQ,K,V 6BT H2                O(BT H + H2 )
                                                                O   H + 1 1
➁ Q, K = RoPE(Q, K)    6BT H             O(BT H)                O(1)  BT
                                                                    1+ 1
                                                                        
                                                                  
➂ O = Attn(Q, K,V )    4BT 2ND + 4BT 2N O(BT 2N + BT ND)        O     D
                                                                    D + 1 1 T
                                                                  
                                                                         
➃ X = OWO              2BT H2            O(BT H + H2 )          O
                                                                    H + 1 1
                                                                      BT
                                                                        
                                                                  
➄ X = Add&Norm(X)      5BT H             O(BT H + H)            O  1+ 1
                                                                      BT
                                                                  
                                                                          BT 
➅ G, U = X[WG,WU   ]   4BT HH'           O(BT H + BT H' + HH' ) O   H + 1 1 1
                                                                       H' + 1
➆ D = Swish(G) · U     2BT H'            O(BT H' )              O(1)
                                                                  
                                                                          BT 
➇ X = DWD              2BT HH'           O(BT H + BT H' + HH' ) O   H + 1 1 1
                                                                       H' + 1
                                                                  
                                                                        
➈ X = Add&Norm(X)      5BT H             O(BT H + H)            O  1+ 1
                                                                      BT
```

TABLE 20: The computation, data transfer, and arithmetic intensity during the decoding stage. Table source: [983].

## Links

- Continues in: [9.4.2 System-level Optimization (part 2)](/papers/llm-survey/9-4-2-system-level-optimization-part-2.md)
- Parent section: [9.4 Analysis and Optimization for Model Inference](/papers/llm-survey/9-4-analysis-and-optimization-for-model-inference.md)
- Previous section: [9.4.1 Analysis of Inference Efficiency](/papers/llm-survey/9-4-1-analysis-of-inference-efficiency.md)
- Paper overview: [A Survey of Large Language Models](/papers/llm-survey/overview.md)
