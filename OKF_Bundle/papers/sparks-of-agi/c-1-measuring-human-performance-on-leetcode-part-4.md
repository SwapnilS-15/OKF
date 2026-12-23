---
type: Paper Section
title: "C.1 Measuring human performance on LeetCode (part 4 of 4)"
description: "Sparks of AGI, C Appendix for the Coding section › C.1 Measuring human performance on LeetCode (part 4 of 4), pp. 114–116."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["C Appendix for the Coding section", "C.1 Measuring human performance on LeetCode"]
pages: [114, 116]
part: [4, 4]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=114"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 114–116"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# C.1 Measuring human performance on LeetCode (part 4 of 4)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › C Appendix for the Coding section › C.1 Measuring human performance on LeetCode · pp. 114–116*

[p. 114]

Human: Wow, this looks amazing! Maybe just one slight suggestion, I am seeing the edges showing up in the legends. As there are many of

them, they eat up a lot space. Can you tell me where in the code I can make them disappear from the legend?

AI: Sure, you can make the edges disappear from the legend by adding the argument showlegend=False to the go.Scatter trace that draws

the edges.

Human: Great, that works perfectly! One last thing, could you please remove all the title names and crew names? They clutter the plot.

Instead, can you make them appear only when I move mouse onto them?

AI: Sure, you can remove the text of title names by using the mode argument in the go.Scatter trace that draws the title nodes. For

example, you can modify the code as follows:

\# Draw the title nodes by their size and color

for i, node\_type in enumerate(node\_types): fig.add\_trace(go.Scatter(x=[pos[node][0] for node in G.nodes() if G.nodes[node]['type'] == node\_type], y=[pos[node][1] for node in G.nodes() if G.nodes[node]['type'] == node\_type], mode='markers', name=node\_type, marker=dict(symbol=node\_shapes[i], size=[G.nodes[node]['size'] for node in G.nodes() if G.nodes[node]['type'] == node\_type], color=[colors[G.nodes[node]['community']] for node in G.nodes() if G.nodes[node]['type'] == node\_type], line=dict(width=1, color='grey')), text=[G.nodes[node]['name'] for node in G.nodes() if G.nodes[node]['type'] == node\_type], hoverinfo='text'))

[p. 115]

GPT-4

C.3 More examples on visualization Prompt: Can you write a pyplot code of the following 3D plot: Dot plot x(t), y(t), z(t) = (1 - t)^0.5 \* sin(5\* pi \* t), (1 - t)^0.5 \*cos(5\* pi \* t), C\*(1 - t) + 0.5(1 - C \* C). -I want to have 101 dots in the interval, from t = 0 to t = 1 with a gap 0.01. Name the dote d\_1, d\_2,..., d\_{101} where d1 is for t = 0 and d\_{101} is for t = 101 -I want to animate the plot using the following way: -The colors of the dots form a rainbow, and it's changing gradually every 0.2 seconds. -The size of the i-th dot is proportional to i^1.5. -Initially, C = 1, and C changes from 1 to 0 and then from 0 to 1 every 10 seconds. -Add a horizontal plane in the plot, the z-axis is the current mean of those points.

Figure C.1: An impressive visualization created by GPT-4 from vague human instructions. GPT-4

successfully interprets what it means by “colors form a rainbow and changing gradually every 0.2

seconds”, GPT-4 also sets all other details in the plot exactly as instructed, including the timings.

[p. 116]

GPT-4

C.4 Example for 2D HTML game development Prompt: Can you write a 2D tank war game in HTML with Javascript? You can use a square to represent the tank, a triangle to represent the front of the tank, and use a ball to represent the bullet shell. I want to generate some random walls at the beginning of the game, and when the shell hits the wall, the wall disappears. The player wins the game if he destroys all enemy tanks. If the player's tank gets hit, then he loses the game. The player uses WASD to control the moves of the tank, and uses space to fire a shell. The enemy tanks are moving randomly and fire randomly. Above, we ask GPT-4 to write a 2D tank war game in HTML with JavaScript, using a vague level of

specification. The game involves complex logic and state management for the enemy, player, shell, and wall

objects, as well as logic for collisions. Again, GPT-4 produces a fully functioning game, even adding “common

sense” unspecified details such as “shells should disappear after they hit a wall”. It is also able to edit the

game according to user requests. In contrast, ChatGPT not only refuses to create the game, but produces

code for a square and a triangle that does not move according the WASD keys. It does not move at all, it

only points down when ‘d’ is pressed and up when ‘a’ is pressed (and even that is wrong, as ‘w’ should point

up, and ‘s’ down).

## Links

- Previous part: [C.1 Measuring human performance on LeetCode (part 3)](/papers/sparks-of-agi/c-1-measuring-human-performance-on-leetcode-part-3.md)
- Next section: [C.5 Example for graphical user interface programming](/papers/sparks-of-agi/c-5-example-for-graphical-user-interface-programming-part-1.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)
