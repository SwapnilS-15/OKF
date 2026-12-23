---
type: Paper Section
title: "C.1 Measuring human performance on LeetCode (part 3 of 4)"
description: "Sparks of AGI, C Appendix for the Coding section › C.1 Measuring human performance on LeetCode (part 3 of 4), pp. 113–114."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["C Appendix for the Coding section", "C.1 Measuring human performance on LeetCode"]
pages: [113, 114]
part: [3, 4]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=113"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 113–114"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# C.1 Measuring human performance on LeetCode (part 3 of 4)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › C Appendix for the Coding section › C.1 Measuring human performance on LeetCode · pp. 113–114*

[p. 113]

Human: I think the last suggestion makes a lot sense to me. Could you please implement it for me in Python?

AI: Sure, here is a possible implementation of the network graph in Python, using the networkx, pandas, and plotly libraries. Note that

this is not a fully functional code, and some parts are simplified or omitted for brevity. You will need to load and preprocess the

dataset before running this code.

\# Import the libraries

import pandas as pd

import numpy as np

import networkx as nx

import plotly

import plotly.graph\_objects as go

\# Read the files

\# Filter by titleType and genres

title\_basics = title\_basics.drop(columns=['endYear']).dropna()

title\_basics = title\_basics[title\_basics['startYear']>=2010]

title\_basics = title\_basics[title\_basics['titleType'] == 'movie']

title\_basics = title\_basics[title\_basics['genres'].str.contains('Adventure')]

\# Filter out NaN rows

name\_basics = name\_basics[name\_basics['primaryProfession'].notnull() & name\_basics['knownForTitles'].notnull()]

\# Merge the files

title\_data = title\_data.merge(name\_basics, on='nconst')

\# Create the graph

G = nx.Graph()

\# Add the edges for the relationships between the nodes

\# Use the thickness and opacity of the edges to encode the frequency and strength of the collaborations between the nodes

\# Use some arbitrary functions to calculate the weight of the edges, such as count or mean

for index, row in title\_data.iterrows(): if not ('director' in row['category'] or 'writer' in row['category']): continue tconst = row['tconst'] nconst = row['nconst'] if not G.has\_node(tconst): G.add\_node(tconst, type='title', rating=row['averageRating'], votes=row['numVotes'], name=row['primaryTitle']) G.nodes[tconst]['size'] = 15 \*\* (row['averageRating'] / 5) if not G.has\_node(nconst): G.add\_node(nconst, type=row['category'], name=row['primaryName'], titles=row['knownForTitles']) G.nodes[nconst]['size'] = 10 if G.has\_edge(tconst, nconst): G.edges[tconst, nconst]['weight'] += 1 else: G.add\_edge(tconst, nconst, weight=1) G.edges[tconst, nconst]['width'] = G.nodes[tconst]['rating'] / 10 G.edges[tconst, nconst]['alpha'] = G.edges[tconst, nconst]['weight'] / G.degree[nconst]

\# Use a force-directed layout to place the nodes based on their connections

\# Use a community detection algorithm to partition the nodes into subgroups based on their network structure

\# Use different colors for the nodes based on their community

import community.community\_louvain as community\_louvain

import plotly.colors as pc

pos = nx.spring\_layout(G)

partition = community\_louvain.best\_partition(G)

for node in G.nodes(): G.nodes[node]['community'] = partition[node]

\# Define a continuous color scale, for example, a diverging scale from red to blue

\# This can be a list of colors, a string name of a built-in scale, or a plotly.colors.sequential or plotly.colors.diverging object

colorscale = pc.diverging.Tropic

\# Define a function to get a color from the scale given a normalized value between 0 and 1

def get\_color(value, scale=colorscale): # Use the plotly.colors.find\_intermediate\_color function to interpolate between the colors in the scale # This returns a color in the rgb format, e.g. 'rgb(255,0,0)' return pc.find\_intermediate\_color(scale[0], scale[-1], value, colortype='rgb')

[p. 114]

\# Define a function to get n colors from the scale, evenly spaced

def get\_colors(n, scale=colorscale): # Use the numpy.linspace function to generate n values between 0 and 1 import numpy as np values = np.linspace(0, 1, n) # Use the get\_color function to map each value to a color colors = [get\_color(v, scale) for v in values] return colors

colors = get\_colors(len(set(partition.values())))

\# Create the figure

fig = go.Figure()

\# Draw the nodes by their type, size, and color

node\_types = ['title', 'director', 'writer', 'actor']

node\_shapes = ['circle', 'square', 'triangle-up', 'triangle-down']

\# Draw the title nodes by their size and color

fig.add\_trace(go.Scatter(x=[pos[node][0] for node in G.nodes() if G.nodes[node]['type'] == 'title'], y=[pos[node][1] for node in G.nodes() if G.nodes[node]['type'] == 'title'], mode='markers+text', name='title', marker=dict(symbol='circle', size=[G.nodes[node]['size'] for node in G.nodes() if G.nodes[node]['type'] == 'title'], color=[colors[G.nodes[node]['community']] for node in G.nodes() if G.nodes[node]['type'] == node\_type], line=dict(width=1, color='grey')), text=[G.nodes[node]['name'] for node in G.nodes() if G.nodes[node]['type'] == 'title'], textposition='top center', textfont=dict(size=8), hoverinfo='text', visible=False))

\# Draw the edges by their width and opacity

for edge in G.edges(): x0, y0 = pos[edge[0]] x1, y1 = pos[edge[1]] weight, width, alpha = G.edges[edge].values() fig.add\_trace(go.Scatter(x=[x0, x1], y=[y0, y1], mode='lines', name='edge', hoverinfo='none')

\# Add some labels and legends to the graph

fig.update\_layout(title='', width=800, height=800,

## Links

- Previous part: [C.1 Measuring human performance on LeetCode (part 2)](/papers/sparks-of-agi/c-1-measuring-human-performance-on-leetcode-part-2.md)
- Continues in: [C.1 Measuring human performance on LeetCode (part 4)](/papers/sparks-of-agi/c-1-measuring-human-performance-on-leetcode-part-4.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)
