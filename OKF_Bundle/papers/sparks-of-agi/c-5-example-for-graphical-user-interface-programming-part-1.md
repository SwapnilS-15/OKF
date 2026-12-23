---
type: Paper Section
title: "C.5 Example for graphical user interface programming (part 1 of 3)"
description: "Sparks of AGI, C Appendix for the Coding section › C.5 Example for graphical user interface programming (part 1 of 3), pp. 116–118."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["C Appendix for the Coding section", "C.5 Example for graphical user interface programming"]
pages: [116, 118]
part: [1, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=116"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 116–118"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# C.5 Example for graphical user interface programming (part 1 of 3)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › C Appendix for the Coding section › C.5 Example for graphical user interface programming · pp. 116–118*

[p. 116]

GUI programming, or graphical user interface programming, is the process of designing and implementing

software applications that interact with users through visual elements, such as windows, buttons, menus,

icons, and dialogs. GUI programming is important because it can enhance the usability, accessibility, and

attractiveness of software, as well as facilitate complex tasks and data visualization. However, GUI program-

ming is also difficult, as it requires a combination of skills and knowledge, such as graphic design, user interface

design, event-driven programming, platform-specific libraries and frameworks, and testing and debugging. We

demonstrate that GPT-4 is also an expert in GUI programming, knowing how to create an accurate layout

and handle complicated input events.

[p. 117]

GPT-4

Can you write a python GUI with the following properties: (1). The GUI contains three text fields, one single line (editable) on top, and one large multi-line text field (editable)in the middle, one single line (non-editable) on the bottom. -- I want the multi-line text field to highlight things like a latex compiler. (2). It also contains three buttons: Submit and Cancel and Load. (3). When hitting the submit button, the button becomes unhittable, and -- The program parses the input in the first text field, the input should be of form "-Ai=Bi" for a i = 1, 2, 3 , ..., separated by ; . The program creates a dictionary called input\_parameters with keys of those Ai and values those Bi. --The program parses the second large text field, and store it as a string called input\_text. -- The program calls a function called query\_model (you don't need to write it) with input\_text and input\_parameters as inputs. --The program wait for the query\_model to run, the query\_model will return two strings: result\_str, debug\_info. --The program will fill the bottom text field with the debug\_info, and append the result\_str to the text in the multi-line text field. -The program keeps running query\_model again and again, until either of the following: -(a). the returned result\_str has length <= 10. -(b). The cancel button is hitted. -After the model stops, it saves the text to ./data folder, with name text\_XY, where X is the current time, Y is a k-word summarization of the text.

Figure C.2: GPT-4 writes the program that generates a GUI for query model based on a prompt. GPT-4 analyzes the prompt and extracts the relevant details, such as the layout, the widgets, the labels,

and the actions. It creates a separate thread for query model to avoid blocking the GUI while it runs, and

it sets flags to terminate the thread if the user cancels the operation. It uses a regular expression to identify

and highlight the expressions enclosed by \$ symbols, as the latex compiler does. It also uses the nltk package

to produce a summary of the text after the query model finishes. Furthermore, it infers from common sense

that the load button should allow the user to browse and select a file to load into the text entry, even though

the prompt does not specify this functionality. We test GPT-4’s zero-shot GUI programming ability again by asking it a quite challenging task: Creating

a drawing panel and keeping track of the list of previously drawn objects:

[p. 118]

GPT-4

I want a python drawer GUI in tkinter. I want to have a list of buttons in the bottom, they are: Save/load images (png, jepg, jpg etc) -Draw lines -Draw arrow -Draw curved arrow -Draw Ellipse (only the edge) -Draw rectangle (only the edge) -Enter (multiple lines) Text (with the option to select text size, color and font) -Select color, width -Delete I need a scroll bar on the right, after I draw one object (\*\*such as a line, an arrow , a text field\*\*), it lists the object in the field. When I select the object in the list, it should highlight it. After that when I press delete, it should delete the corresponding object in the drawing that I selected.

Figure C.3: The four pictures are (from top left to bottom right): Before selecting curved arrow,

selecting curved arrow (in 5 seconds), 5 seconds after selecting curved arrow, after deleting

curved arrow. Although GPT-4’s code still needs some improvement for drawing curved arrows, it faithfully implements

the natural language description in all aspects. GPT-4 effectively uses color to emphasize the selected object,

changing it to red for 5 seconds and then restoring it to the original color. GPT-4 also maintains the

consistency of the drawn objects, ensuring that they are removed from the drawing panel when they are

deleted from the list. Moreover, GPT-4 also remembers to show the intermediate object when a user drags

the mouse to draw.

## Links

- Continues in: [C.5 Example for graphical user interface programming (part 2)](/papers/sparks-of-agi/c-5-example-for-graphical-user-interface-programming-part-2.md)
- Previous section: [C.1 Measuring human performance on LeetCode](/papers/sparks-of-agi/c-1-measuring-human-performance-on-leetcode-part-4.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)
