# Objective 3: AI-Assisted Coding and Debugging

## 1. Introduction

AI-assisted coding involves using Artificial Intelligence tools to generate, explain, improve and debug computer programs.

In this objective, ChatGPT was used to generate Python code, identify programming errors, suggest corrections and develop reusable prompt templates.

## 2. AI-Assisted Coding

**Objective:** Generate Python code using natural-language instructions.

**Prompt Used:**

Act as an experienced Python developer. Write a simple Python program to calculate the total and average marks of a student. Store marks in a list and display both results.

**Implementation:**

A Python program was created to calculate the total and average of student marks using the built-in `sum()` function.

**Expected Output:**

```text
Total Marks: 240
Average Marks: 80.0
```

**Observation:**

AI can generate code from natural-language requirements, reducing manual coding effort and helping beginners understand programming concepts.

## 3. AI-Assisted Debugging

**Objective:** Identify and correct programming errors using AI.

A Python program containing a logical error was provided to ChatGPT.

**Incorrect Statement:**

```python
average = total / len(marks) - 1
```

**Identified Error:**

The program unnecessarily subtracts 1 from the calculated average, resulting in an incorrect output.

**Corrected Statement:**

```python
average = total / len(marks)
```

**Correct Output:**

```text
Total Marks: 240
Average Marks: 80.0
```

**Observation:**

AI helped identify the logical error, explain its cause and suggest the corrected code.

## 4. Reusable Prompt Templates

Reusable prompt templates were developed for common programming tasks.

### A. Code Generation Template

```text
Act as an experienced [PROGRAMMING LANGUAGE] developer.

Write a program to [TASK].

Requirements:
1. Use simple and readable code.
2. Follow the given requirements.
3. Include necessary comments.
4. Handle possible errors.
5. Provide the expected output.

Explain the program briefly.
```

### B. Code Debugging Template

```text
Act as an experienced programming debugger.

Analyse the following code:

[PASTE CODE]

Identify:
1. The type of error.
2. The location of the error.
3. The reason for the error.
4. The corrected code.
5. The expected output.

Keep the explanation simple.
```

### C. Code Explanation Template

```text
Act as a programming teacher.

Explain the following code:

[PASTE CODE]

Requirements:
1. Explain the purpose of the program.
2. Explain important statements.
3. Explain the logic step by step.
4. Show the expected output.
5. Use beginner-friendly language.
```

**Observation:**

Reusable prompt templates save time, improve consistency and make AI-assisted programming more efficient.

## 5. Prompt Evaluation

Different prompts were tested for the same programming task.

A basic prompt and a detailed prompt were compared based on their instructions and expected outputs.

The evaluation considered:
- Accuracy
- Completeness
- Clarity
- Output formatting
- Error handling

**Observation:**

Detailed prompts provide clearer requirements and better control over the expected output.

## 6. Conclusion

This objective demonstrated the use of AI in code generation, debugging and program explanation. Reusable prompt templates were developed for repeated programming tasks, and different prompting approaches were evaluated. These techniques help improve coding efficiency, reduce manual effort and enhance productivity.
