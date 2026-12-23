---
type: Paper Section
title: "B Appendix for multimodal and interdisciplinary composition (part 1 of 4)"
description: "Sparks of AGI, B Appendix for multimodal and interdisciplinary composition (part 1 of 4), pp. 105–106."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["B Appendix for multimodal and interdisciplinary composition"]
pages: [105, 106]
part: [1, 4]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=105"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 105–106"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# B Appendix for multimodal and interdisciplinary composition (part 1 of 4)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › B Appendix for multimodal and interdisciplinary composition · pp. 105–106*

[p. 105]

B.1 Further details on integrative ability results GPT-4 (some lines are merged for space saving) <HTML> <head> <style> canvas { border: 1px solid black; } button { margin: 10px; } </style> <script> function randomInt(min, max) { // A function to generate a random integer between min and max (inclusive) return Math.floor(Math.random() \* (max - min + 1) + min);} function randomColor() { // A function to generate a random color in hexadecimal format let hex = '#'; let chars = '0123456789abcdef'; hex += chars[randomInt(0, 15)];} return hex;} // A function to generate a random shape (circle, rectangle, triangle, or line) and draw it on the canvas function randomShape(ctx, width, height) {let shape = randomInt(1, 4); // 1 = circle, 2 = rectangle, 3 = triangle, 4 = line let x, y, r, w, h, x1, y1, x2, y2, x3, y3; let color = randomColor(); ctx.fillStyle = color; ctx.strokeStyle = color; ctx.lineWidth = randomInt(1, 5); switch (shape) {case 1: // circle ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI \* 2); ctx.fill(); break; case 2: // rectangle ctx.fillRect(x, y, w, h); break; case 3: // triangle ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.lineTo(x3, y3); ctx.closePath(); ctx.fill(); break; case 4: // line ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke(); break;}} // A function to generate a random Kandinsky painting on the canvas function generateKandinsky() {let canvas = document.getElementById('canvas'); let ctx = canvas.getContext('2d'); let width = canvas.width; let height = canvas.height; ctx.clearRect(0, 0, width, height); // Clear the canvas let bgColor = randomColor(); // Choose a random background color ctx.fillStyle = bgColor; ctx.fillRect(0, 0, width, height); let numShapes = randomInt(10, 20); // Choose a random number of shapes to draw // Draw each shape} </script> </head> <body> <h1>Random Kandinsky Painting Generator</h1> <button onclick="generateKandinsky()">Generate Kandinsky Painting</button> <canvas id="canvas" width="500" height="500"></canvas> </body> </html>

Figure B.1: Python code generated with the prompt “Produce javascript code which generates

random images in the style of the painter Kandinsky”

[p. 106]

ChatGPT <!DOCTYPE html> <html> <head> <title>Kandinsky Generator</title> </head> <body> <button id="generate-button">Generate Kandinsky Painting</button> <canvas id="kandinsky"></canvas> <script> const canvas = document.getElementById('kandinsky'); const ctx = canvas.getContext('2d'); function generateKandinsky() {// Set the canvas size to a random value between 500 and 800 pixels canvas.width = Math.floor(Math.random() \* 300 + 500); canvas.height = Math.floor(Math.random() \* 300 + 500); // Set the background color to a random pastel color ctx.fillStyle = \`hsl(\${Math.random() \* 360}, 50%, 90%)\`; ctx.fillRect(0, 0, canvas.width, canvas.height); // Draw a random number of circles with random sizes, positions, and colors const numCircles = Math.floor(Math.random() \* 20 + 10); for (let i = 0; i < numCircles; i++) {const x = Math.random() \* canvas.width; const y = Math.random() \* canvas.height; const radius = Math.random() \* 100 + 50; ctx.beginPath(); ctx.arc(x, y, radius, 0, 2 \* Math.PI); ctx.fillStyle = \`hsl(\${Math.random() \* 360}, 50%, 50%)\`; ctx.fill();}} // Add an event listener to the button to generate a new Kandinsky painting when clicked const button = document.getElementById('generate-button'); button.addEventListener('click', generateKandinsky); // Generate an initial Kandinsky painting generateKandinsky(); </script> </body> </html>

Figure B.2: Python code generated with the prompt “Produce javascript code which generates

random images in the style of the painter Kandinsky”

## Links

- Continues in: [B Appendix for multimodal and interdisciplinary composition (part 2)](/papers/sparks-of-agi/b-appendix-for-multimodal-and-interdisciplinary-composi-part-2.md)
- Previous section: [A GPT-4 has common sense grounding](/papers/sparks-of-agi/a-gpt-4-has-common-sense-grounding-part-4.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)
