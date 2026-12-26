# Reusable Summarization Workflow

## Purpose

To convert lengthy information into concise, meaningful and structured summaries while preserving the important details.

## Prompt Template

You are an expert summarization assistant.

Your task is to summarize the content provided below.

**Input Content:**
{{input_text}}

**Target Audience:**
{{audience}}

**Desired Output Format:**
{{output_format}}

**Word Limit:**
{{word_limit}}

### Instructions

1. Identify the main ideas and important facts.
2. Remove unnecessary repetition and irrelevant details.
3. Preserve the original meaning and context.
4. Organize the information using suitable headings, bullet points or paragraphs.
5. Include important conclusions and action items, if applicable.
6. Use language appropriate for the target audience.
7. Do not introduce information that is not present in the original content.
8. Follow the specified output format and word limit.

### Expected Output

- Brief Summary
- Main Points
- Important Findings
- Action Items or Conclusions (if applicable)

## Example Usage

**Input:** A lengthy article explaining the applications of data analytics in healthcare.

**Audience:** College students

**Output Format:** Bullet points

**Word Limit:** 100 words

**Expected Result:** A concise summary covering the important applications without unnecessary details.

## Reusability

Replace the input content, audience, output format and word limit to summarize different types of information across different domains.
