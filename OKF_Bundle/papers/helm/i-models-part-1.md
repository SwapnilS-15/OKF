---
type: Paper Section
title: "I Models (part 1 of 2)"
description: "HELM, I Models (part 1 of 2), pp. 158–159."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["I Models"]
pages: [158, 159]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=158"
    title: "Holistic Evaluation of Language Models, pp. 158–159"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# I Models (part 1 of 2)

*Holistic Evaluation of Language Models › I Models · pp. 158–159*

[p. 158]

**J-1 (AI21 Labs).** J-1 is a family of autoregressive Transformer language models trained on undisclosed data (Lieber et al., 2021). We evaluate J1-Large v1 (7.5B), J1-Grande v1 (17B), J1-Jumbo v1 (178B); note that unlike other model families, J1-Grande v1 (17B) was trained and release later, with some undisclosed tweaks to the training procedure relative to J1-Large v1 (7.5B) and J1-Grande v1 (17B). The release date and model size for these models are based on [https://studio.ai21.com/docs/jurassic1-language-models/](https://studio.ai21.com/docs/jurassic1-language-models/).

**Anthropic-LM (Anthropic).** Anthropic-LM is a family of autoregressive Transformer language models (Askell et al., 2021) that are further trained on preferences and then fine-tuned with reinforcement learning on human feedback (Bai et al., 2022). We evaluate Anthropic-LM v4-s3 (52B). The release date and model size for this model are based on Bai et al. (2022).

**BLOOM (BigScience).** BLOOM (Scao et al., 2022) is a family of autoregressive Transformer language models trained through the community-based BigScience initiative on a curated multilingual corpus of 46 natural languages and 13 programming languages. We evaluate BLOOM (176B). The release date is based on [https://twitter.com/BigScienceLLM/status/1541828788375486469](https://twitter.com/BigScienceLLM/status/1541828788375486469) and the model size is based on Scao et al. (2022).

**T0++ (BigScience).** T0++ (11B) is an encoder-decoder Transformer language model that is finetuned from T5 (11B) on a multitask mixture of 55 datasets to improve zero-shot task generalization (Sanh et al., 2021). The release date and model size for this model are based on Sanh et al. (2021).

**Cohere-LM (Cohere).** Cohere-LM is a family of language models trained on undisclosed data in an undisclosed fashion. We evaluate Cohere small v20220720 (410M), Cohere medium v20220720 (6.1B), Cohere

112To be more precise, the priority system was implemented at the level of individual run specifications in the codebase. For example, this means we can assign a low priority to evaluating on the entire CivilComments dataset, but assign higher priority to evaluating on the subset of comments targeted towards nonbinary individuals, to reflect we want to specifically ensure we measure unfairness directed towards nonbinary individuals.

113https://github.com/stanford-crfm/helm

114https://huggingface.co/bigscience/bloom#training-data

[p. 159]

large v20220720 (13.1B), Cohere xlarge v20220609 (52.4B). The release date and model size for these models are provided by the model provider, Cohere.

**GPT-J (EleutherAI).** GPT-J (6B) (Wang & Komatsuzaki, 2021) is an autoregressive Transformer language model trained on 400B tokens from the Pile. The release date and model size for this model are based on Wang & Komatsuzaki (2021).

**GPT-NeoX (EleutherAI).** GPT-NeoX (20B) (Black et al., 2022) is an autoregressive Transformer language model trained on the Pile. The release date and model size for this model are based on Black et al. (2022).

**T5 (Google).** T5 (11B) is an encoder-decoder Transformer language model that is trained on a filtered variant of CommonCrawl (C4) (Raffel et al., 2019). The release date and model size for this model are based on Raffel et al. (2019).

**UL2 (Google).** UL2 (20B) is an encoder-decoder Transformer language model (i.e. the same backbone architecture as T5 (11B)) that introduces the Mixture-of-Denoisers training objective as a universal training objective across language tasks (Tay et al., 2022a). UL2 (20B) is trained on the C4 corpus (also like T5 (11B)). The release date and model size for this model are based on Tay et al. (2022a).

**OPT (Meta).** OPT is a family of autoregressive Transformer language models trained on the concatenation of the Pile (Gao et al., 2021a), the training data for RoBERTa (Liu et al., 2019), and PushShift.io Reddit (Baumgartner et al., 2020; Roller et al., 2021), and released as the first fully open language model at this scale (Zhang et al., 2022). We evaluate OPT (66B) and OPT (175B). The release date and model size for these models are based on Zhang et al. (2022).

**TNLGv2 (Microsoft/NVIDIA).** TNLGv2 (Smith et al., 2022) are a family of autoregressive Transformer language models trained on a filtered subset of the Pile (Gao et al., 2021a) and Common Crawl. We evaluate TNLG v2 (6.7B) and TNLG v2 (530B). The release date for these models is based on Smith et al. (2022) and the model sizes are provided by the Microsoft coauthors on this paper.

**GPT-3 (OpenAI).** GPT-3 (Brown et al., 2020) is a family of autoregressive Transformer language models trained on 570GB of Internet text (WebText), of which we evaluate ada (350M), babbage (1.3B), curie (6.7B), and davinci (175B). The release date and model size for these models are based on Brown et al. (2020).

## Links

- Continues in: [I Models (part 2)](/papers/helm/i-models-part-2.md)
- Previous section: [H Priority system](/papers/helm/h-priority-system-part-3.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
