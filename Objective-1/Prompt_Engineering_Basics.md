# Objective 1: Understanding Prompt Engineering

## 1. Introduction

Prompt Engineering is the process of designing and writing effective instructions (prompts) to obtain accurate, relevant and useful responses from Artificial Intelligence models.

A prompt acts as an input given to an AI model. The quality of the prompt significantly influences the quality of the output.

## 2. Types of Prompting

### A. Zero-Shot Prompting

Zero-shot prompting is a technique in which an AI model is given a task without providing any examples. The model uses its existing knowledge to understand and complete the task.

**Example:**

Prompt:
"Explain data analytics in simple words."

Expected Output:
Data analytics is the process of collecting, processing and analysing data to identify useful information and support decision-making.

**Applications:**
- General questions and answers.
- Simple explanations.
- Basic text generation.
- Sentiment classification.

### B. Few-Shot Prompting

Few-shot prompting involves providing a few examples along with instructions so that the AI model understands the expected pattern and produces similar outputs.

**Example:**

Prompt:

Classify the following sentences as Positive, Negative or Neutral.

- "I love this product." – Positive
- "The service was terrible." – Negative
- "The product is available." – Neutral

Now classify:
"The delivery was excellent."

Expected Output: Positive.

**Applications:**
- Text classification.
- Data extraction.
- Consistent formatting.
- Repetitive tasks.

### Difference Between Zero-Shot and Few-Shot Prompting

| Zero-Shot | Few-Shot |
|-----------|----------|
| No examples are provided. | A few examples are provided. |
| Relies on existing model knowledge. | Uses examples to understand the expected pattern. |
| Suitable for simple tasks. | Useful for tasks requiring consistency. |
| Requires fewer prompt tokens. | Usually requires more prompt tokens. |

## 3. Components of an Effective Prompt

### A. Role
A role tells the AI model what identity or expertise it should adopt.

Example: "Act as a data analytics teacher."

### B. Context
Context provides background information about the task.

Example: "I am a beginner learning Python programming."

### C. Instructions
Instructions clearly explain what the AI should do.

Example: "Explain linear regression with a simple real-world example."

### D. Constraints
Constraints define limitations or conditions that the AI must follow.

Example: "Explain in exactly five points using simple language."

### Complete Prompt Example

"Act as a data analytics teacher. I am a beginner learning data analytics. Explain linear regression with a simple real-world example. Use exactly five points and avoid complicated mathematical terminology."

This prompt combines role, context, instructions and constraints to obtain a relevant response.

## 4. Practical Experiments

The following experiments were performed using an AI chatbot to understand different prompting techniques.

### Experiment 1: Zero-Shot Prompting

**Prompt:**
Explain data analytics in simple words.

**Output:**
Data analytics is the process of collecting and analysing data to find useful information and make better decisions.

**Observation:**
The AI generated a relevant response without requiring any examples.

### Experiment 2: Few-Shot Prompting

**Prompt:**
Classify the following sentences as Positive, Negative or Neutral.

Examples:
- "I love this product." – Positive
- "The service was terrible." – Negative
- "The product is available." – Neutral

Classify: "The delivery was excellent."

**Output:**
Positive.

**Observation:**
The examples helped the AI understand the expected classification pattern.

### Experiment 3: Role and Context

**Prompt:**
Act as a Python programming teacher. I am a beginner. Explain loops with a simple example.

**Output:**
Loops are used to execute a block of code repeatedly. A for loop can be used to print numbers from 1 to 5.

**Observation:**
Providing a role and context made the explanation more suitable for a beginner.

### Experiment 4: Instructions and Constraints

**Prompt:**
Explain SQL in exactly five bullet points. Use simple language and avoid complicated technical terms.

**Output:**
1. SQL stands for Structured Query Language.
2. It is used to communicate with databases.
3. It helps retrieve information.
4. It can insert, update and delete records.
5. It helps organise and manage data.

**Observation:**
Constraints helped generate an output in the required format and length.

## 5. Importance of Prompt Engineering

1. Improves the relevance and accuracy of AI-generated responses.
2. Reduces ambiguity and misunderstandings.
3. Saves time by generating outputs in the required format.
4. Helps automate repetitive tasks.
5. Improves productivity in programming, writing and research.

## 6. Practical Applications

- **Education:** Explaining concepts, creating notes and generating practice questions.
- **Programming:** Writing code, identifying errors and debugging programs.
- **Business:** Summarising reports and drafting professional emails.
- **Research:** Collecting information and comparing ideas.
- **Content Creation:** Generating descriptions and presentations.

## 7. Conclusion

Prompt engineering is an important skill for effectively using AI tools. Understanding zero-shot and few-shot prompting and using roles, contexts, instructions and constraints helps generate more accurate, relevant and structured outputs. These techniques form the foundation for using AI efficiently in personal and professional tasks.
