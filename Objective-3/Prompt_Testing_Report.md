# Prompt Evaluation and Testing Report

## 1. Objective

To evaluate how different prompt structures influence AI-generated code and identify which prompting approach provides clearer and more complete results.

## 2. Prompts Tested

### Prompt A – Basic Prompt

"Write Python code to calculate the average of student marks."

### Prompt B – Detailed Prompt

"Act as a Python developer. Write a Python program to calculate the average of student marks stored in a list.

Requirements:
1. Calculate the total marks.
2. Calculate the average.
3. Display both results.
4. Use simple Python code.
5. Include the expected output."

## 3. Evaluation Criteria

The prompts were evaluated using the following criteria:

| Criteria | Description |
|---|---|
| Accuracy | Correctness of the generated code. |
| Completeness | Whether all requirements are satisfied. |
| Clarity | Whether the code is easy to understand. |
| Formatting | Whether the output is properly presented. |
| Error Handling | Whether possible errors are considered. |

## 4. Comparison of Prompts

| Criteria | Prompt A | Prompt B |
|---|---|---|
| Instructions | Basic | Detailed |
| Requirements | Not specified | Clearly specified |
| Expected output | Not requested | Requested |
| Code readability | Not specified | Simple code requested |
| Output control | Limited | Better control |

## 5. Testing and Observations

The basic prompt provides the AI with a general programming task, whereas the detailed prompt provides additional requirements and output expectations.

The comparison demonstrates that:
- Clear instructions reduce ambiguity.
- Specifying requirements improves output completeness.
- Defining the expected output helps with verification.
- Reusable prompts improve consistency.
- Generated programs must be executed and tested before accepting them.

## 6. Conclusion

Prompt evaluation helps understand how different instructions affect AI-generated outputs. Detailed prompts generally provide better control over the response by specifying the role, task, requirements and expected format. Testing and comparing prompts helps identify suitable prompting approaches for different programming tasks.
