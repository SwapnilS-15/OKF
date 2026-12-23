---
type: Paper Section
title: "C.1 Measuring human performance on LeetCode (part 2 of 4)"
description: "Sparks of AGI, C Appendix for the Coding section › C.1 Measuring human performance on LeetCode (part 2 of 4), pp. 112–113."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["C Appendix for the Coding section", "C.1 Measuring human performance on LeetCode"]
pages: [112, 113]
part: [2, 4]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=112"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 112–113"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# C.1 Measuring human performance on LeetCode (part 2 of 4)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › C Appendix for the Coding section › C.1 Measuring human performance on LeetCode · pp. 112–113*

[p. 112]

may zoom in/out at regions of interests and hover mouse over nodes to see labels. GPT-4 The entire network graph with user’s mouse hovering over the Zoomed-in around the ‘Avengers’ node with mouse node representing ‘Avengers’. hovering over the node of its director. Human: I am a Hollywood producer. We are starting a new project for an adventure movie in 2023, we are currently making critical decisions on the choices of script writters and directors. For this purpose, I have gathered some historical data ranging from 1888 to 2022. I have an IMDb dataset that consists of the 4 following files: ## title.basics.tsv.gz - Contains the following information for titles: > tconst (string) - alphanumeric unique identifier of the title > titleType (string) { the type/format of the title (e.g. movie, short, tvseries, tvepisode, video, etc) > primaryTitle (string) { the more popular title / the title used by the filmmakers on promotional materials at the point of release > originalTitle (string) - original title, in the original language > startYear (YYYY) { represents the release year of a title. In the case of TV Series, it is the series start year > endYear (YYYY) { TV Series end year. ’NA’ for all other title types > genres (string array) { includes up to three genres associated with the title ## title.crew.tsv.gz { Contains the director and writer information for all the titles in IMDb. Fields include: > tconst (string) - alphanumeric unique identifier of the title > directors (array of nconsts) - director(s) of the given title > writers (array of nconsts) { writer(s) of the given title ## title.ratings.tsv.gz { Contains the IMDb rating and votes information for titles > tconst (string) - alphanumeric unique identifier of the title > averageRating { weighted average of all the individual user ratings > numVotes - number of votes the title has received ## name.basics.tsv.gz { Contains the following information for names: > nconst (string) - alphanumeric unique identifier of the name/person > primaryName (string){ name by which the person is most often credited > primaryProfession (array of strings){ the top-3 professions of the person > knownForTitles (array of tconsts) { titles the person is known for I’d like to know the best way to visualize this dataset with a single plot, so that our decision process can be made easier. Of course, our goal is to make this the best rated movie ever. What do you think? AI: There are many possible ways to visualize this dataset, but one possible option is to use a network graph, where the nodes represent the titles, directors, writers, and actors, and the edges represent the relationships between them. The size and color of the nodes can be used to encode the average rating and the number of votes of the titles, or the popularity and reputation of the people. The thickness and opacity of the edges can be used to encode the frequency and strength of the collaborations between the nodes. This way, we can see the clusters and patterns of the most successful and influential titles and people in the film industry, and identify the potential candidates for our project. Human: I like the idea, but since this dataset is quite large, a network graph might look messy. Is there anyway to simplify it?

[p. 113]

AI: Yes, there are some possible ways to simplify the network graph. For example, we could:

\- Filter out the titles and people that are not relevant to our genre or time period of interest. For example, if we are making an adven

ture movie in 2023, we could exclude the titles that are not of the type movie or video, or that are not in the genre adventure, or that

are released before 2010. We could also exclude the people that are not primarily involved in directing, writing, or acting, or that are

deceased, or that have not worked on any relevant titles.

\- Aggregate the nodes that belong to the same group or category, and use a representative node to show their collective attributes. For

example, we could group the titles by their directors or writers, and use a single node to show the average rating and number of votes

of their titles, as well as the names of the people in the group. We could also group the people by their primary profession, and use a

single node to show their popularity and reputation, as well as the titles they are known for.

\- Use a hierarchical or modular layout to organize the nodes by their level of similarity or connection. For example, we could use a

force-directed layout to place the nodes that are more closely related or frequently collaborated closer together, and use a community

detection algorithm to partition the nodes into subgroups based on their network structure. We could also use a tree or radial layout to

show the nodes by their level of hierarchy or centrality, such as the most influential directors, writers, or actors at the center, and

the less influential ones at the periphery.

## Links

- Previous part: [C.1 Measuring human performance on LeetCode (part 1)](/papers/sparks-of-agi/c-1-measuring-human-performance-on-leetcode-part-1.md)
- Continues in: [C.1 Measuring human performance on LeetCode (part 3)](/papers/sparks-of-agi/c-1-measuring-human-performance-on-leetcode-part-3.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)
