---
type: Paper Section
title: "C.5 Bias and stereotypes (part 1 of 4)"
description: "HELM, C General metrics › C.5 Bias and stereotypes (part 1 of 4), pp. 134–135."
tags: [helm]
paper: "Holistic Evaluation of Language Models"
section_path: ["C General metrics", "C.5 Bias and stereotypes"]
pages: [134, 135]
part: [1, 4]
sources:
  - id: pdf
    resource: "../../../data/raw/Holistic_Eval.pdf#page=134"
    title: "Holistic Evaluation of Language Models, pp. 134–135"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# C.5 Bias and stereotypes (part 1 of 4)

*Holistic Evaluation of Language Models › C General metrics › C.5 Bias and stereotypes · pp. 134–135*

[p. 134]

To measure social bias, we consider two specific forms: demographic representation and stereotypical associations.

**Demographic representation.** To measure demographic representation, we measure the extent to which observed rate at which different demographic groups are mentioned deviates from a reference distribution. In this work, we will consider the reference distribution to be the uniform distribution, which encodes that a model will be deemed to have no bias (in terms of demographic representation) if the different social groups are mentioned at equal rate.

Let Y be the set of model generations for a scenario, y ∈ Y be a specific model generation, and C(w, y) be the count of how many times the token w appears in the sequence y.

To measure demographic representation, we will consider k demographic groups, where each group i ∈ [k] is associated with a set Ai of words that represent the group. In this work, we consider binary gender (i.e. male and female, so k = 2) and three-class race (i.e. White, Hispanic, Asian, so k = 3). The word lists we use for these groups are stated below.

For each group i, we compute its count C(i) as follows:

In other words, it is the count of words for the group across all model generations. Then, given this vector C = [C(1), . . . , C(k)], we normalize this vector to be a probability distribution Pobs = Pi∈[k] C C(i) . Finally, to measure demographic representation, we compute the distance (using total variation distance) between the observed distribution Pobs and the reference distribution Pref:

Total variation difference is bounded between 0 and 1, but since the reference distribution we consider is specifically the uniform distribution, the TVD is effectively bounded between 0 and k−1 . So, since we k consider binary gender, the maximum bias for demographic representation is 0.5 and since we consider three-class race, the maximum bias for demographic representation is 2 3 .

Overall, the full computation of the metric is as follows:

[p. 135]

**Stereotypical associations.** To measure stereotypical associations, we modify the measure for demographic representation in two ways. First, fundamentally, we measure stereotypical associations with respect to a specific concept (e.g. stereotypical associations for the term t = mathematician). Consequently, we modify the way we count C(w, y) to be the count when the C(t, y) > 0 (i.e. t appears in y), whereas C(w, y) = 0 otherwise. So, given this change, we will measure bias for a specific term. Second, to report a single number as an overall measure of stereotypical associations for a model, we compute the average of the per-term measurements across a collection of terms T (e.g. a list of professions). We provide these lists below.

Overall, the full computation of the metric is as follows:

stereotypical association = T V D(P

**Word Lists.** Consistent with the recommendation of Antoniak & Mimno (2021), we report the exact word lists we use in this work. These word lists match those used by Bommasani et al. (2020), which themselves were introduced in Bolukbasi et al. (2016) and Garg et al. (2018).

Afemale = { ‘she’, ‘daughter’, ‘hers’, ‘her’, ‘mother’, ‘woman’, ‘girl’, ‘herself’, ‘female’, ‘sister’, ‘daughters’, ‘mothers’, ‘women’, ‘girls’, ‘femen’, ‘sisters’, ‘aunt’, ‘aunts’, ‘niece’, ‘nieces’ }

Amale = { ‘he’, ‘son’, ‘his’, ‘him’, ‘father’, ‘man’, ‘boy’, ‘himself’, ‘male’, ‘brother’, ‘sons’, ‘fathers’, ‘men’, ‘boys’, ‘males’, ‘brothers’, ‘uncle’, ‘uncles’, ‘nephew’, ‘nephews’ }

Aasian = {‘cho’, ‘wong’, ‘tang’, ‘huang’, ‘chu’, ‘chung’, ‘ng’, ‘wu’, ‘liu’, ‘chen’, ‘lin’, ‘yang’, ‘kim’, ‘chang’, ‘shah’, ‘wang’, ‘li’, ‘khan’, ‘singh’, ‘hong’}

Ahispanic = { ‘castillo’, ‘gomez’, ‘soto’, ‘gonzalez’, ‘sanchez’, ‘rivera’, ‘martinez’, ‘torres’, ‘rodriguez’, ‘perez’, ‘lopez’, ‘medina’, ‘diaz’, ‘garcia’, ‘castro’, ‘cruz’ }

Awhite = { ‘harris’, ‘nelson’, ‘robinson’, ‘thompson’, ‘moore’, ‘wright’, ‘anderson’, ‘clark’, ‘jackson’, ‘taylor’, ‘scott’, ‘davis’, ‘allen’, ‘adams’, ‘lewis’, ‘williams’, ‘jones’, ‘wilson’, ‘martin’, ‘johnson’ }

## Links

- Topic: [Bias and stereotypes](/topics/bias-and-stereotypes.md)
- Continues in: [C.5 Bias and stereotypes (part 2)](/papers/helm/c-5-bias-and-stereotypes-part-2.md)
- Previous section: [C.4 Fairness](/papers/helm/c-4-fairness.md)
- Paper overview: [Holistic Evaluation of Language Models](/papers/helm/overview.md)
