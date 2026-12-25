# Objective 2: Structured Outputs and Prompt Writing

## 1. Introduction

AI models can generate different types of outputs depending on the prompts provided. Prompt engineering helps control the structure, format and quality of these outputs.

In this objective, different prompts were designed and tested for structured data extraction, summarization, classification and content generation.

## 2. Experiment 1: Obtaining Structured Outputs (JSON)

**Objective:** To obtain information in a structured JSON format using an AI prompt.

**Prompt:**

Act as a data extraction assistant. Extract the following student information and return it strictly in valid JSON format.

Student: Ananya  
Age: 20  
Department: Computer Science  
CGPA: 9.2  
Status: Passed

Use the keys: name, age, department, cgpa and status. Return only JSON.

**Output:**

```json
{
  "name": "Ananya",
  "age": 20,
  "department": "Computer Science",
  "cgpa": 9.2,
  "status": "Passed"
}
```

**Observation:** Specifying the required keys and JSON format helps obtain structured information instead of an ordinary paragraph.

## 3. Experiment 2: Summarization

**Objective:** To summarize lengthy information while retaining important points.

**Prompt:**

Act as a summarization assistant. Summarize the given paragraph in exactly three bullet points using simple language.

**Input:** A paragraph explaining data analytics, its process, applications and techniques.

**Output:**

- Data analytics involves collecting, cleaning and analysing data to find useful insights.
- Organizations use it to understand customers, improve operations and identify trends.
- It uses techniques such as statistical analysis, visualization and predictive modelling.

**Observation:** Specifying the number of bullet points and language helps control the length and style of the summary.

## 4. Experiment 3: Classification

**Objective:** To classify customer reviews into predefined sentiment categories.

**Prompt:**

Act as a sentiment analysis assistant. Classify each customer review as Positive, Negative or Neutral.

Reviews:
1. The product quality is excellent.
2. I am disappointed with the service.
3. The product arrived yesterday.
4. I absolutely love this purchase.
5. The delivery was very late and disappointing.

Return the results in a table.

**Output:**
| Review                                        | Sentiment |
| --------------------------------------------- | --------- |
| The product quality is excellent.             | Positive  |
| I am disappointed with the service.           | Negative  |
| The product arrived yesterday.                | Neutral   |
| I absolutely love this purchase.              | Positive  |
| The delivery was very late and disappointing. | Negative  |
**Observation:** Providing predefined categories helps AI classify information consistently.

## 5. Experiment 4: Content Generation

**Objective:** To generate professional content using AI.

**Prompt:**

Act as a professional email writing assistant. Write a formal email requesting an internship opportunity in Data Analytics.

Requirements:
- Use a professional and polite tone.
- Include a suitable subject line.
- Mention interest in learning data analytics.
- Keep the email within 120 words.
- Include a proper greeting and closing.

**Output:** 
Dear Hiring Manager,

I am writing to express my interest in an internship opportunity in Data Analytics at your organization.

I am currently pursuing a B.Tech in Computer Science with a specialization in Artificial Intelligence and Machine Learning. I have basic knowledge of Python, SQL, and data analysis, and I am eager to gain practical experience and develop my skills by working on real-world projects.

I would be grateful for an opportunity to learn and contribute to your team.

Thank you for your time and consideration. I look forward to hearing from you.

Best regards,  
Sushma Dokka

**Observation:** Providing the purpose, tone and length helps generate content according to specific requirements.

## 6. Python Implementation: JSON Validation

Python provides a built-in `json` module to process and validate JSON data.

A Python program was implemented using `json.loads()` to convert a JSON string into Python data and display its key-value pairs.
**PROGRAM:**

import json

# Sample JSON output received from AI
response = '''
{
    "name": "Alex",
    "age": 20,
    "department": "Computer Science",
    "cgpa": 9.2,
    "status": "Passed"
}
'''

# Convert JSON string into Python data
data = json.loads(response)

# Display the extracted information
print("Valid JSON format")

for key, value in data.items():
    print(key, ":", value)

**Output:**

```text
Valid JSON format
name : Alex
age : 20
department : Computer Science
cgpa : 9.2
status : Passed
```

This demonstrates how structured AI outputs can be processed programmatically.

## 7. Conclusion

This objective demonstrated how prompt engineering can be used to obtain structured outputs and generate different types of content. Experiments were performed using summarization, classification, generation and JSON formatting. Python's JSON module was also used to process structured data. These techniques are useful for automating tasks and improving productivity.
