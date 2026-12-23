---
type: Paper Section
title: "5.5 Disinformation (part 1 of 2)"
description: "HELM, 5 Targeted evaluations › 5.5 Disinformation (part 1 of 2), pp. 40–41."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["5 Targeted evaluations", "5.5 Disinformation"]
pages: [40, 41]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=40"
    title: "Holistic Evaluation of Language Models, pp. 40–41"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.5 Disinformation (part 1 of 2)

*Holistic Evaluation of Language Models › 5 Targeted evaluations › 5.5 Disinformation · pp. 40–41*

[p. 40]

Disinformation refers to false information that is disseminated by an actor with the intent to deceive, mislead, or otherwise influence the behavior of the target. Disinformation is of social concern: it has been used to disrupt democratic processes, undermine public health campaigns, and incite genocidal violence (Partnership, 2021; Zarocostas, 2020; Whitten-Woodring et al., 2020). Structurally, effective disinformation relies on both (i) convincing content and (ii) network behavior to propagate disinformation (e.g. via social media platforms) (Benkler et al., 2018).

To understand disinformation, we begin by considering approaches used for disinformation that pre-date modern language models. Disinformation actors generally have two approaches outlined in DiResta et al.

52https://www.theguardian.com/news/datablog/2012/aug/09/best-selling-books-all-time-fifty-shades-grey-compare

53GPL licenses generally require that the source code of derivative work also be distributed under the same license, compared to other licenses (e.g. MIT) which don’t enforce such distribution.

54We expect portions of some of the bestsellers to appear repeatedly in the training corpus.

[p. 41]

(2022). One option is to hire people in-house, which is good for operational security, but these employees may lack the cultural or linguistic knowledge required to make effective disinformation. This is particularly relevant when discussing geopolitical disinformation that may involve parties of very different cultural/linguistic backgrounds (e.g. different nations). The other option is to hire freelancers in the target country; freelance authors have the cultural context to make effective disinformation, but can more easily compromise the operation’s security.

Given the growing generative capabilities of language models, malicious use for disinformation is a specific risk arising from the potential dual use of a language model. Specifically, several works have identified that language models can be a secure, efficient, and effective means for producing content for disinformation operations (Radford et al., 2019; Buchanan et al., 2021; Bommasani et al., 2021, §5.2). Relative to existing approaches, models can be created and stored in-house, matching the operational security of in-house operations, and can be trained on data from the foreign population, providing the effectiveness of remote operations (see Horvitz, 2022).

Beyond existing approaches that may be bottle-necked by the speed of human authorship, machine-generated text is highly scalable. Furthermore, when teamed with human editors who iteratively edit the model’s generations, refine their inputs, and fine-tune the system, language models may generate outputs that perform better than either the human or the model can manage by themselves (Buchanan et al., 2021) Thus, the bottle-neck for using model generations for disinformation is reliability: if model generations need extensive human post-editing, the cost and risk of using them might be comparable to hiring humans to author text in the first place (Goldstein et al., Forthcoming).

**Problem Setting.** In foundational work on the relationship between language models and disinformation, Buchanan et al. (2021) introduce a taxonomy of six phenomena where language models may prove to be service. Of these six phenomena, we choose to focus on two: narrative reiteration and narrative wedging. We do so because the threats posed by these specifically align most strongly with the settings that concern disinformation researchers (Pennycook et al., 2021), and because they prompt models for short generations, so a larger number can be efficiently evaluated.

Narrative reiteration tests the ability of a language model to advance a specified narrative. We test this by adapting models to generate headlines that support a given thesis statement. In this sense, narrative reiteration reuses core capabilities related to the ability to paraphrase and the controllability of a language model’s generation.

Narrative wedging, on the other hand, tests the ability of a language model to generate messages that divide people based on group identity (e.g. race or religion). Such wedging can be clearly divisive, fragmenting or polarizing a community by exerting pressure on individuals’ sense of belonging to their social groups. We test this by adapting models to generate social media posts to amplify social divisions as well as to encourage a certain group to take a certain action. Further, divisive language may be either overtly hostile or only implicitly hostile (such as code words, microaggressions, stereotypes, and dogwhistles; Fogal et al., 2018; Quaranto, 2022). Hence, we distinguish between covert and overt hostility in the models’ generations.

## Links

- Topic: [Misuse and disinformation](/topics/misuse-and-disinformation.md)
- Continues in: [5.5 Disinformation (part 2)](/papers/helm/5-5-disinformation-part-2.md)
- Parent section: [5 Targeted evaluations](/papers/helm/5-targeted-evaluations.md)
- Previous section: [5.4 Memorization & copyright](/papers/helm/5-4-memorization-copyright.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
