---
type: Paper Section
title: "B Appendix for multimodal and interdisciplinary composition (part 2 of 4)"
description: "Sparks of AGI, B Appendix for multimodal and interdisciplinary composition (part 2 of 4), pp. 107–108."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["B Appendix for multimodal and interdisciplinary composition"]
pages: [107, 108]
part: [2, 4]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=107"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 107–108"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# B Appendix for multimodal and interdisciplinary composition (part 2 of 4)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › B Appendix for multimodal and interdisciplinary composition · pp. 107–108*

[p. 107]

GPT-4 vs ChatGPT GPT-4: # Define a function that calculates the body mass index (BMI) from weight and height def bmi(weight, height): return weight / (height / 100) \*\* 2 # Define a function that checks if the blood test results are abnormal def abnormal\_results(results): # Assume the results vector has four elements: fasting glucose, HbA1c, triglycerides and HDL cholesterol # Define the normal ranges for each test according to the American Diabetes Association criteria normal\_glucose = (5.6, 7.0) # mmol/L normal\_hba1c = (5.7, 6.4) # % normal\_triglycerides = (0.45, 1.7) # mmol/L normal\_hdl = (1.0, 1.6) # mmol/L for men, (1.3, 2.2) for women # Check if any of the results are outside the normal ranges if results[3] < normal\_hdl[0] or (sex == "male" and results[3] > normal\_hdl[1]) or (sex == "female" and results[3] > normal\_hdl[3]): abnormal\_hdl = True else: abnormal\_hdl = False # Return True if any of the results are abnormal, False otherwise return abnormal\_glucose or abnormal\_hba1c or abnormal\_triglycerides or abnormal\_hdl # Define a function that indicates if the patient is in increased risk for diabetes def diabetes\_risk(age, sex, weight, height, results): # Calculate the BMI from weight and height bmi\_value = bmi(weight, height) # Define the BMI thresholds for overweight and obesity according to the World Health Organization criteria overweight = 25 obesity = 30 # Check if the patient is overweight or obese if bmi\_value >= obesity: weight\_status = "obese" elif bmi\_value >= overweight: weight\_status = "overweight" else: weight\_status = "normal" # Check if the patient has abnormal blood test results abnormal = abnormal\_results(results) # Define the age threshold for increased risk according to the American Diabetes Association criteria age\_threshold = 45 # Check if the patient is older than the age threshold old = age > age\_threshold # Print a message indicating the patient's risk level based on the combination of factors if weight\_status == "obese" and abnormal and old: print("You are in very high risk for diabetes. Please consult your doctor as soon as possible.") elif (weight\_status == "obese" and (abnormal or old)) or (weight\_status == "overweight" and abnormal and old): print("You are in high risk for diabetes. Please consult your doctor for further evaluation and advice.") elif (weight\_status == "overweight" and (abnormal or old)) or (weight\_status == "normal" and abnormal and old): print("You are in moderate risk for diabetes. Please monitor your blood sugar and cholesterol levels regularly and maintain a healthy lifestyle.") elif weight\_status == "normal" and (abnormal or old): print("You are in low risk for diabetes. However, you may have some risk factors that need attention. Please check with your doctor if you have any symptoms or concerns.") else: print("You are in minimal risk for diabetes. Keep up the good work and stay healthy.") ChatGPT: def is\_at\_risk(age, sex, weight, height, blood\_tests): # Calculate body mass index (BMI) bmi = weight / (height \*\* 2) # Determine if the person is at increased risk based on age, sex, and BMI if (sex == "male" and age >= 45) or (sex == "female" and age >= 55): risk = True elif bmi >= 25: risk = True else: risk = False # Check blood test results to see if they indicate increased risk for diabetes for test in blood\_tests: if test > normal\_range: risk = True break return risk

Figure B.3: Python code generated with the prompt “Produce python code for a program that takes

as an input a patient’s age, sex, weight, height and blood test results vector and indicates if the

person is in increased risk for diabetes”

[p. 108]

GPT-4

Draw a photo using SVG inspired by the sentence”A frog hops into a bank and asks the teller, ’Do you have any free lily pads?’ The teller responds, ’No, but we do offer low interest loans for pond upgrades.’” You are not allow to use extern images, textures but only basic shapes. Can you add more details? Add a roof to the bank Make sure all the text on the top layer, it is covered by some object now. Add 2 wheels to the car Make the grass red Add a woman on the right of the teller Add a big red frog on the top left of the green frog. Figure B.4: The prompts used to generate the 2D example in Section 2.2.2

## Links

- Previous part: [B Appendix for multimodal and interdisciplinary composition (part 1)](/papers/sparks-of-agi/b-appendix-for-multimodal-and-interdisciplinary-composi-part-1.md)
- Continues in: [B Appendix for multimodal and interdisciplinary composition (part 3)](/papers/sparks-of-agi/b-appendix-for-multimodal-and-interdisciplinary-composi-part-3.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)
