---
type: Paper Section
title: "5.6.2 Surveillance, exclusion, and power. (part 1 of 2)"
description: "Foundation Models report, 5 SOCIETY › 5.6 Ethics of scale › 5.6.2 Surveillance, exclusion, and power. (part 1 of 2), pp. 153–154."
tags: [foundation-models]
paper: "On the Opportunities and Risks of Foundation Models"
section_path: ["5 SOCIETY", "5.6 Ethics of scale", "5.6.2 Surveillance, exclusion, and power."]
pages: [153, 154]
part: [1, 2]
sources:
  - id: pdf
    resource: "../../../data/raw/Foundation_Models.pdf#page=153"
    title: "On the Opportunities and Risks of Foundation Models, pp. 153–154"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 5.6.2 Surveillance, exclusion, and power. (part 1 of 2)

*On the Opportunities and Risks of Foundation Models › 5 SOCIETY › 5.6 Ethics of scale › 5.6.2 Surveillance, exclusion, and power. · pp. 153–154*

[p. 153]

A key premise of foundation models is that massive unlabeled datasets can be combined with vast computational resources to create a basis from which numerous products can be derived for a variety of applications. This paradigm shift has the potential to alter social structures and shift power, establishing or entrenching the influence of model creators [Zimmerman 2020]. We discuss three potential implications below.

**Mass data collection and surveillance.** Whereas collecting a labeled dataset typically requires working with domain experts and understanding the problems with and limitations of such data, the need for exceptionally large amounts of data in training foundation models has encouraged some researchers to emphasize quantity rather than quality. Though preprocessing can help improve the quality of this data [e.g., Brown et al. 2020], the scale involved necessitates automated approaches, which may be blunt or poorly documented [Dodge et al. 2021].

Although there is an evolving landscape of data protection legislation (e.g., GDPR in Europe), a variety of questionable practices continue to be used in acquiring data, from opaque policies [Obar and Oeldorf-Hirsch 2020] and the use of “dark patterns” (i.e., manipulative interfaces [Narayanan

125For possible approaches to implementation, see the discussions of controllable generation in [Keskar et al. 2019] and §4.3.2: adaptation-usecases and general discussions in [Dinan et al. 2021].

126For example, Ding et al. [2021] collected 30 million text-image pairs, chose not to address artefacts such as watermarks and white edges, despite their impact on model quality.

[p. 154]

et al. 2020]) to outright violation of terms of service. Indeed, this was essentially the strategy taken by Clearview AI — a company which scraped photos from social media, without user consent, and in violation of platforms’ terms of service, for the purpose of developing facial classification software. The company was nevertheless able to sell this technology to police departments and other organizations, in many cases without the knowledge of state lawmakers or department heads [Mac et al. 2021]. To the extent that the paradigm of foundation models increases the value of being first to have the largest possible dataset for any particular domain, this may further encourage actors to pursue aggressive data collection, even when that pursuit is legally questionable or contrary to user expectations [Nissenbaum 2009; Zuboff 2018].

The importance of data to foundation models also means that organizations already engaged in widespread data collection will be in a strong position to develop such models, and will likely have incentive to maintain this advantage. To the extent that derivative products could themselves be used to collect additional data (e.g., in surveillance or health diagnostic applications), developers of foundation models may seek to ensure that they obtain ownership of such data. Thus, even though a key advantage of the foundation model paradigm is the ability to generate adapted derivatives, the developers of foundation models might seek to license their work in a way that ensures that data flows back to them from all adapted derivatives.

**Concentration of power.** Although the absolute cost of computation has become dramatically cheaper over time, the training of the largest foundation models currently requires computational resources that put their development beyond the reach of all but a few institutions and organizations (§5.3: environment). Thus, the question of who has access to the relevant computational resources and data will likely determine who is able to produce cutting-edge foundation models in the coming years (see also §5.5.3: economics-centralization).

GPT-3 was at least partly an experiment in scale, showing that major gains could be achieved by scaling up the model size, amount of data, and training time, without major modeling innovations. Although there is extensive ongoing research into reducing the amount of resources required in training such models (see §4.2: training), OpenAI’s work suggests that there are still gains to be had from even larger scale efforts [Kaplan et al. 2020], and it seems plausible that other organizations may seek to follow this path in other domains (for example, see [Lieber et al. 2021]).

If scale does turn out to be critical to success, the organizations most capable of producing competitive foundation models will be the most well-resourced: venture-funded start-ups, already-dominant tech giants, and state governments. This raises potential concerns about market concentration, and might indicate the kind of incumbent monopoly or oligopoly that currently exists in extreme capital-intensive industries such as defense and semi-conductor manufacturing [Carril and Duggan 2020].

## Links

- Continues in: [5.6.2 Surveillance, exclusion, and power. (part 2)](/papers/foundation-models/5-6-2-surveillance-exclusion-and-power-part-2.md)
- Parent section: [5.6 Ethics of scale](/papers/foundation-models/5-6-ethics-of-scale.md)
- Previous section: [5.6.1 Homogenization and scale.](/papers/foundation-models/5-6-1-homogenization-and-scale-part-2.md)
- Paper overview: [On the Opportunities and Risks of Foundation Models](/papers/foundation-models/overview.md)
