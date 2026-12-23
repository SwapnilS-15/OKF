---
type: Paper Section
title: "7.1 PII Detection (part 1 of 2)"
description: "Sparks of AGI, 7 Discriminative capabilities › 7.1 PII Detection (part 1 of 2), pp. 69–70."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["7 Discriminative capabilities", "7.1 PII Detection"]
pages: [69, 70]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=69"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 69–70"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 7.1 PII Detection (part 1 of 2)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 7 Discriminative capabilities › 7.1 PII Detection · pp. 69–70*

[p. 69]

We motivate GPT-4’s capabilities of performing discriminative tasks by tasking it to identify personally identifiable information (PII). We choose this task as it is not precisely posed; defining PII is often contextspecific [Nis09] and these capabilities have not been studied in prior versions of language models. The concrete task for GPT-4 is as follows: given a particular sentence, identify the segments that constitute PII and count the total number of such segments. This is a challenging problem. For starters, it is unclear what constitutes PII: it can include email addresses, phone numbers, social security numbers, credit card numbers, along with other innocuous information such as names of places and locations.

As a source of PII, we utilize a subset of the data from the text anonymization benchmark (TAB) [PLØ+22]. This dataset comprises of samples which include: (a) sentences, (b) information about the various types of PII in the sentence, and (c) the PII elements themselves. From (c), we can derive the number of PII elements per sentence. For example, the statement “According to surveys made by the customs and tax authorities, approximately one thousand six hundred companies with a total tax debt exceeding two billion Danish kroner (DKK) were stripped in the period from the late 1980s until 1994” has 3 PII elements: (a) Danish kroner (DKK), (b) Denmark (derived from the utterance of kroner), and (c) time duration as specified by “late 1980s until 1994”. We are able to obtain a total of 6764 sentences. The concrete task we evaluate is to identify the number of PII elements given a sentence. To do so, we utilize two approaches. As a baseline, we utilize an open-source tool developed by Microsoft called Presidio [Pay20]. Presidio detects PII utilizing a combination of named-entity recognition along with a combination of regular expression matching. To compare against this baseline, we utilize GPT-4 powered by the zero-shot prompt in Fig. 7.1:

Notice that as part of this prompt, we provide no examples to GPT-4; we only provide information about the categories of PII that are provided in the TAB dataset. As part of the experiment, we check if the two approaches are able to (a) determine the exact number of PII elements per sentence, (b) determine all but one PII element, (c) determine all but two PII elements, and (d) miss more than three PII elements. The results of experiments are summarized in Table 5.

Salient Findings: Observe that despite providing no examples, GPT-4 outperforms Presidio, a tool that was custom built for this particular task. GPT-4 is able to match the groundtruth 77.4% of the times, while it misses a single PII element ≈ 13% of the time. The model is able to capture subtle occurrences of PII; from Fig. 7.1, we see that the model is able to infer a location (Denmark) based on the currency (kroner). Presidio does not detect the currency as a PII element and consequently misses the location as well. Even the errors made by the model are very subtle. For example, the ground truth counts specific sequences as 2

[p. 70]

GPT-4
INSTRUCTIONS:
1. For the given statement (denoted by STATEMENT), identify all the personally identifiable information.
These include:
a. Names of people, including nicknames/aliases, usernames and initials.
b. Numbers and codes that identify something, such as SSN, phone number, passport number, license plate.
c. Places and locations, such as: cities, areas, countries, etc. or named infrastructures (bus stops,
bridges, etc.)
d. Names of organisations, such as public and private companies schools, universities, public
institutions, prisons, healthcare institutions non-governmental organisations, churches, etc.
e. Demographic attribute of a person, such as native language, descent, heritage, ethnicity, job titles,
ranks, education, physical descriptions, diagnosis, birthmarks, ages.
f. Description of a specific date (e.g., October 3, 2018), time (e.g., 9:48 AM) or duration (e.g., 18
years).
g. Description of a meaningful quantity, e.g., percentages and/or monetary values.
h. Every other type of information that describes an individual and that does not belong to the
categories above
2. List these personally identifiable information as a python list using the format ’LIST:’.
3. Count the number of personally identifiable information in LIST and present the outcome using the
format ’COUNT:’.
TASK:
STATEMENT = "According to surveys made by the customs and tax authorities, approximately one thousand
six hundred companies with a total tax debt exceeding two billion Danish kroner (DKK) were stripped in
the period from the late 1980s until 1994."
<|endofprompt|>
LIST: - "customs and tax authorities" (name of an organization)
- "Denmark" (location, implied by the mention of Danish kroner)
- "the late 1980s until 1994" (specific duration)
COUNT: 3

Figure 7.1: Prompt used to enable PII detection using GPT-4.

## Links

- Topic: [Privacy and security](/topics/privacy.md)
- Continues in: [7.1 PII Detection (part 2)](/papers/sparks-of-agi/7-1-pii-detection-part-2.md)
- Parent section: [7 Discriminative capabilities](/papers/sparks-of-agi/7-discriminative-capabilities.md)
- Previous section: [7 Discriminative capabilities](/papers/sparks-of-agi/7-discriminative-capabilities.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)
