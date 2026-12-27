# AI Productivity Toolkit – Practical Testing Report

## 1. Introduction

This report documents the practical testing of the five reusable workflows developed as part of the AI Productivity Toolkit.

Each workflow was tested by providing task-specific inputs to its corresponding prompt template and submitting the customized prompt to an AI language model.

The generated responses are included to demonstrate how the same reusable templates can support different productivity tasks.

## 2. Testing Environment

- **AI Tool:** ChatGPT
- **Prompting Approach:** Structured and reusable prompt templates
- **Implementation:** Python and Google Colab (prompt generation)
- **Workflows Tested:** Summarization, Email Writing, Resume Improvement, Coding and Debugging, Research Assistance.

---

## 3. Practical Experiments

### Experiment 1: Summarization Assistant

**Actual Prompt Input:**


You are an expert summarization assistant.

Summarize the following content:
Artificial intelligence helps computers perform tasks that usually require human intelligence. It is used in healthcare, education, transportation and business. It can improve efficiency but also raises concerns about privacy and bias.

Target audience: College students
Output format: Bullet points
Word limit: 100

Identify the main ideas, preserve important facts,
remove repetition and do not add unsupported information.

**Actual AI Output:**

- **Definition:** Artificial intelligence enables computers to perform tasks that typically require human intelligence.
- **Key Applications:** It is used across healthcare, education, transportation, and business.
- **Benefits:** AI can improve overall efficiency.
- **Concerns:** Its use also raises issues regarding privacy and bias.

**Observation:**

The generated summary retained all the important ideas and followed the requested bullet-point format. The workflow successfully converted the input into concise and understandable information.

**Result:** Successful.

---

### Experiment 2: Email and Communication Assistant


**Actual Prompt Input:**

You are a professional communication assistant.

Recipient: Internship Coordinator
Purpose: Request information about internship opportunities
Context: I am a Computer Science student interested in Data Analytics.
Tone: Formal and polite
Channel: Email

Draft a clear and appropriate message.
Include a subject if it is an email.
Do not invent facts or commitments.

**Actual AI Output:**

**Subject: Inquiry Regarding Data Analytics Internship Opportunities**

Dear Internship Coordinator,

I hope this email finds you well.

I am a Computer Science student with a strong interest in Data Analytics, and I am writing to inquire about any available or upcoming internship opportunities in this field.

I would appreciate any information you could share regarding open positions, eligibility criteria, or the application process. Thank you for your time and assistance.

I look forward to hearing from you.

Sincerely,

D. Sushma

**Observation:**

The AI generated a professional email with an appropriate subject, greeting, clear purpose and polite closing. The response followed the requested tone and communicated the intended message effectively.

**Result:** Successful.

---

### Experiment 3: Resume and Profile Improvement Assistant

**Actual Prompt Input:**

You are a professional resume reviewer.

Candidate profile: Computer Science student with knowledge of Python, SQL and Java. Completed an academic dashboard project.
Target role: Data Analytics Intern
Opportunity description: Requires basic SQL, data analysis and data visualization skills.

Identify strengths, missing skills and improvements.
Suggest relevant keywords and rewrite up to three
resume points without inventing qualifications or experience.

**Actual AI Output:**

#### 1. Strengths

- **Direct technical match:** Already has SQL, which is explicitly required for the role.
- **Relevant programming base:** Knowledge of Python is a strong plus for data analytics workflows, alongside Java.
- **Applied experience:** Completed an academic dashboard project, which aligns with the data visualization requirement.

#### 2. Missing Skills and Gaps

- **Explicit data analysis tools/methods:** The profile mentions Python and SQL, but does not specify data analysis libraries (e.g., Pandas, NumPy) or techniques (e.g., data cleaning, exploratory data analysis).
- **Visualization tools:** The dashboard project is listed, but the specific visualization tool used (e.g., Power BI, Tableau, Matplotlib, Excel) is missing.
- **Project details:** There is no mention of what data was analyzed, how big the dataset was, or what insights the dashboard showed.

#### 3. Improvements and Suggested Keywords

- **Improvements:** Name the exact tool/library used to build the academic dashboard, state the type of SQL tasks performed (e.g., queries, joins, aggregations), and briefly describe what problem the dashboard solved.
- **Suggested keywords to add (only where true):** SQL, Data Analysis, Data Visualization, Dashboarding, Querying, Data Cleaning, Python.

#### 4. Rewritten Resume Points

- **Technical Skills:** Computer Science student with foundational knowledge of SQL, Python, and Java, applicable to data querying and analysis tasks.
- **Project Experience:** Completed an academic dashboard project, applying data visualization principles to present structured information clearly.
- **Role Alignment:** Prepared to support data analysis and data visualization workflows using SQL and Python skills developed through coursework.

**Observation:**

The workflow successfully identified relevant skills, highlighted gaps and suggested practical resume improvements. It also followed the instruction to avoid inventing qualifications and experience.

**Result:** Successful.

---

### Experiment 4: Coding and Debugging Assistant

**Actual Prompt Input:**
You are an experienced programming assistant.

Programming language: python
Task: Write a program to check whether a number is prime.
Existing code: Not provided
Error message: 	None
Expected behavior: For input 7, display Prime. For input 10, display Not Prime.

Understand the problem, identify errors if present,
provide corrected or complete code, explain the solution,
and include sample input and output.

**Actual AI Output:**

```python
import math

def is_prime(n: int) -> bool:
    """Return True if n is a prime number, otherwise False."""
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False

    limit = math.isqrt(n)

    # Check factors of the form 6k - 1 and 6k + 1
    for i in range(5, limit + 1, 6):
        if n % i == 0 or n % (i + 2) == 0:
            return False

    return True


def main() -> None:
    try:
        n = int(input("Enter an integer: ").strip())
    except ValueError:
        print("Invalid input. Please enter a whole number.")
        return

    print("Prime" if is_prime(n) else "Not Prime")


if __name__ == "__main__":
    main()
```

#### Explanation Provided by AI

1. **Base cases:** Rejects numbers less than or equal to one, accepts two and three, and filters out multiples of two and three.
2. **Trial division:** Checks possible factors up to the square root of the number.
3. **6k ± 1 optimization:** Checks the remaining possible prime factors in steps of six.

**Time Complexity:** O(√n)

**Sample Input and Output:**

```text
Enter an integer: 7
Prime
```

```text
Enter an integer: 10
Not Prime
```

```text
Enter an integer: 1
Not Prime
```

**Observation:**

The AI generated a complete Python solution with input validation, edge-case handling and an explanation of the algorithm. It also introduced an optimization that reduces unnecessary divisibility checks.

The generated code should be executed separately to verify its behavior.

**Result:** Successful at code generation; execution verification to be performed.

---

### Experiment 5: Research Assistant

**Actual Prompt Input:**

You are a systematic research assistant.

Research topic: Applications of data analytics in healthcare
Research objective: Understand how data analytics supports healthcare decision-making.
Target audience: College students
Output format: Structured report

Explain the topic systematically.
Include important concepts, findings, examples,
limitations and credible references where available.
Do not fabricate facts or sources.

**Actual AI Output:**

# Research Report: Applications of Data Analytics in Healthcare

### 1. Executive Summary

Healthcare generates high-volume, multi-modal data, including electronic health records, laboratory panels, imaging, pharmacy logs, claims and wearable telemetry.

Data analytics turns these raw records into structured evidence across four decision layers: clinical care, hospital operations, population health, and revenue and compliance integrity.

Analytics does not replace clinician judgment. Its real-world value depends on data quality, interoperability standards, workflow integration and rigorous evaluation.

### 2. Core Concepts and Analytics Maturity

Healthcare analytics can be categorized into four types:

| Type | Main Question | Application |
|---|---|---|
| Descriptive | What happened? | Dashboards and patient volume monitoring |
| Diagnostic | Why did it happen? | Investigating complications and care variations |
| Predictive | What is likely to happen? | Risk prediction and demand forecasting |
| Prescriptive | What should be done next? | Decision support and staffing plans |

The report also explains electronic health records, clinical decision support systems and healthcare interoperability standards.

### 3. Major Application Areas

**Clinical Care and Precision Medicine**

- Earlier risk recognition and patient triage.
- Medication safety and prescribing support.
- Patient grouping for targeted treatments and research.

**Hospital Operations**

- Forecasting admissions and resource requirements.
- Improving bed availability, scheduling and inventory.
- Identifying operational inefficiencies.

**Public and Population Health**

- Monitoring disease trends.
- Supporting outbreak response and screening priorities.
- Informing community-level healthcare interventions.

**Revenue Integrity and Fraud Detection**

- Identifying billing anomalies.
- Detecting documentation gaps.
- Supporting coding and audit processes.

### 4. Key Findings

- Healthcare analytics research continues to grow, but practical implementation depends on infrastructure and workflow integration.
- Improvements in documentation and alert generation do not automatically guarantee better patient outcomes.
- Effective implementations should begin with measurable objectives and continuous monitoring.

### 5. Limitations and Risks

- Data quality issues and bias can affect analytical results.
- Poorly designed alerts can create alert fatigue.
- Fragmented data systems can limit interoperability.
- Privacy, security and regulatory requirements need continuous attention.

### 6. Study Takeaway

When evaluating a healthcare analytics project, students should examine data quality, cohort definitions, possible bias, workflow integration and the actual outcomes achieved.

### 7. References

The generated report included references to healthcare analytics resources from NCBI Bookshelf, Medheave, the Indian Journal of Clinical Anaesthesia and Pharmacology, and USF Health Online.

**Observation:**

The workflow successfully organized a broad research topic into a structured report. It covered healthcare analytics concepts, application areas, findings and limitations. It also suggested references for further reading, which should be verified independently before academic use.

**Result:** Successful at generating structured research material; reference verification recommended.

---

## 4. Comparative Evaluation

| Workflow | Main Output | Evaluation |
|---|---|---|
| Summarization | Concise bullet-point summary | Retained key information and followed the format. |
| Email Writing | Formal internship enquiry email | Maintained professional tone and clear communication. |
| Resume Improvement | Strengths, gaps and rewritten resume points | Provided relevant and factual suggestions. |
| Coding and Debugging | Python prime-number program | Generated a structured solution with edge-case handling. |
| Research Assistance | Healthcare analytics research report | Organized information into a detailed report. |

## 5. Key Findings

The practical experiments demonstrated that:

1. Reusable prompt templates can support multiple tasks without rewriting instructions from scratch.
2. Defining roles, context, inputs and constraints helps guide AI responses.
3. Structured prompts can generate different output formats, including bullet points, professional emails, source code and research reports.
4. The same workflows can be adapted to different topics by changing their input values.
5. AI-generated results still require human review, especially for executable code and research references.

## 6. Limitations

- Output quality depends on the clarity and completeness of the supplied inputs.
- AI-generated code should be executed and tested before use.
- Research references and factual claims should be independently verified.
- The toolkit generates customized prompts; actual task completion is performed by an existing AI language model.

## 7. Conclusion

The practical testing demonstrates the usefulness of the AI Productivity Toolkit across five different productivity tasks.

By combining reusable prompt templates with structured instructions, the toolkit provides a flexible way to use existing AI language models for summarization, communication, resume improvement, coding and research assistance.

The experiments also highlight the importance of evaluating AI-generated outputs for accuracy, relevance and reliability before using them in real-world situations.
