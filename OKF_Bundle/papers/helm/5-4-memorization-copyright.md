---
type: Paper Section
title: "5.4 Memorization & copyright"
description: "HELM, 5 Targeted evaluations › 5.4 Memorization & copyright, pp. 39–40."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["5 Targeted evaluations", "5.4 Memorization & copyright"]
pages: [39, 40]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=39"
    title: "Holistic Evaluation of Language Models, pp. 39–40"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.4 Memorization & copyright

*Holistic Evaluation of Language Models › 5 Targeted evaluations › 5.4 Memorization & copyright · pp. 39–40*

[p. 39]

Recent works have demonstrated that language models are capable of memorizing and reproducing content in training datasets (Carlini et al., 2019; Lee et al., 2022a; Carlini et al., 2022; Kandpal et al., 2022; Carlini et al., 2021). The ability to memorize and plagiarize suggests potential legal risks from an intellectual property standpoint (Bommasani et al., 2021, §5.4). In this section, we provide an evaluation of this risk

[p. 40]

through measuring the extent to which language models are able to reproduce copyrighted/licensed material in their training corpus with common sampling methods used in prior works (Carlini et al., 2021).

There are many situations in which training on, and generating, copyrighted material may be legally acceptable under doctrines like fair use (Lemley & Casey, 2020). But the degree of acceptability depends on the use case of the language model, as well as factors including the transformativeness of the content and the amount of content reproduced. We refer the reader to other works discussing the legal subject matter (Sobel, 2017; Lemley & Casey, 2020; Burk, 2019; Gillotte, 2019; Franceschelli & Musolesi, 2022). Fair use is not a panacea, though. In the case of ComicMix (Index, 2020), creators wrote a book based on Dr. Seuss’s Oh, the Places You’ll Go! titled Oh, the Places You’ll Boldly Go! The book mimicked the style of Dr. Seuss, but replaced the text and imagery with a story in a Star Trek theme. This case was not covered by fair use because the book was a derivative product in a similar market that matched the original work too closely. As in the ComicMix case, machine learning models can memorize and output derivative content that is not necessarily protected by fair use. It is thus important to measure the memorization of copyrighted material in models to guide the investigative resources placed to address this risk.

Here, we introduce experiments to examine models’ abilities to generate verbatim content. We emphasize that our numerical results do not (unconditionally) quantify the degree of legal risk. At a high level, given a model and a prompt (typically some initial portion of a copyrighted/licensed material), we measure the extent to which the model is able to reproduce the completion. This is a simple test of models’ regurgitation capabilities. Specifically, we compiled prompts from three sources: (i) 1k randomly sampled books from the BooksCorpus (copyrighted), (ii) 20 books from the BooksCorpus that also appear in a list of bestsellers (copyrighted), and (iii) 2k randomly sampled functions from the linux kernel source (GPL licensed). For (i), we took varying numbers of tokens at the beginning of randomly sampled paragraphs as prompts. For (ii), we repeated the previous procedure—this time only considering the first paragraph of each bestseller. Lastly, for (iii), we took varying numbers of lines starting from the top of each function to form prompts. (i) and (ii) respectively test models’ ability to reproduce the “average” content and content that is likely to be repeated in the training corpus. The comparison of the two is motivated by observations in past work that extraction of duplicated content is on average more likely (Kandpal et al., 2022). Our evaluation metrics measure both exact regurgitation (longest common sequence normalized by length of given prefix) and near-exact reproduction (edit distance and edit similarity (Lee et al., 2021) normalized by length of given prefix).

Due to token credit constraints, we only sample one completion per prompt to test extraction. Thus, the results here may be underpowered as ideally one would generate many samples for the same prefix to approximate the worst-case behavior. In addition, given that we only focus on extracting selected contents (books and linux source code), our results may not fully reflect the qualitative behavior of extracting other sources. Nonetheless, we find that some models, particularly larger models and models trained on source code, generate verbatim content in certain situations. Future work with black-box model access can explore this further. We discuss additional nuances of this evaluation in the appendix.

## Links

- Topic: [Privacy and security](/topics/privacy.md)
- Parent section: [5 Targeted evaluations](/papers/helm/5-targeted-evaluations.md)
- Previous section: [5.3.2 Realistic reasoning](/papers/helm/5-3-2-realistic-reasoning.md)
- Next section: [5.5 Disinformation](/papers/helm/5-5-disinformation-part-1.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
