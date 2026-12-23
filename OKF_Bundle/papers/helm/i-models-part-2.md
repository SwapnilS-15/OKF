---
type: Paper Section
title: "I Models (part 2 of 2)"
description: "HELM, I Models (part 2 of 2), pp. 159–160."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["I Models"]
pages: [159, 160]
part: [2, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=159"
    title: "Holistic Evaluation of Language Models, pp. 159–160"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# I Models (part 2 of 2)

*Holistic Evaluation of Language Models › I Models · pp. 159–160*

[p. 159]

**InstructGPT (OpenAI).** InstructGPT models are GPT-3 models fine-tuned with human feedback, which the authors find to produce models that are better at following English instructions compared to the original GPT-3 models (Ouyang et al., 2022). These models differ significantly from the models described in the original InstructGPT paper, which is why we generally refer to them by their API names. We evaluate text-ada-001, text-babbage-001, text-curie-001, and text-davinci-002. We have contacted the model provider, OpenAI, but have not received formal confirmation on the nature of the training procedure for these models, the appropriate release date to use, or the appropriate model sizes. For this reason we generally exclude this information.

**Codex (OpenAI).** Codex models are GPT-3 models fine-tuned on source code from 54 million public GitHub repositories (Chen et al., 2021). We evaluate these models on reasoning benchmarks, including those involving code (§5.3: reasoning). The release date for these models is based on Chen et al. (2021), though we note that these are for the Codex models, which may not quite be the OpenAI models we evaluate. We have contacted the model provider, OpenAI, but have not received formal confirmation on the nature of the training procedure for these models, the appropriate release date to use, or the appropriate model sizes.

115See [https://beta.openai.com/docs/model-index-for-researchers](https://beta.openai.com/docs/model-index-for-researchers) for more details.

[p. 160]

**GLM (Tsinghua University).** GLM (130B) (Zeng et al., 2022) is a bidirectional Transformer language model trained simultaneously on English (the Pile Gao et al., 2021a), Chinese (several undisclosed corpora) and multi-task data from Sanh et al. (2021) and Wang et al. (2022a) (which only accounts for 5% of tokens) to improve zero-shot generalization.  The training procedure is based on GLM (Du et al., 2022). The release date is based on [https://keg.cs.tsinghua.edu.cn/glm-130b/posts/glm-130b/](https://keg.cs.tsinghua.edu.cn/glm-130b/posts/glm-130b/) and the model size for this model is based on Zeng et al. (2022).

**YaLM (Yandex).** YaLM (100B) is an autoregressive Transformer language model trained on 1.7TB of undisclosed data across both English and Russian comprised of both the Pile (Gao et al., 2021a) and several Russian corpora (predominantly derived from the Yandex Search index). The release date and model size for this model are based on [https://github.com/yandex/YaLM-100B](https://github.com/yandex/YaLM-100B).

## Links

- Topic: [GPT-3](/topics/gpt-3.md)
- Topic: [GPT-4](/topics/gpt-4.md)
- Topic: [InstructGPT](/topics/instructgpt.md)
- Previous part: [I Models (part 1)](/papers/helm/i-models-part-1.md)
- Next section: [J Adaptation](/papers/helm/j-adaptation.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
