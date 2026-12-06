
# 🎓 CampusAI — Intelligent Student Assistance Platform

![Python](https://img.shields.io/badge/Python-3.14-blue)
![Ollama](https://img.shields.io/badge/Inference-Ollama-black)
![Streamlit](https://img.shields.io/badge/Frontend-Streamlit-red)
![Version](https://img.shields.io/badge/Version-1.0-blue)
![Tests](https://img.shields.io/badge/Tests-13%2F13-brightgreen)

## 1. Project Overview

CampusAI is an intelligent student assistance platform built using Python, local Large Language Models (LLMs), intelligent tool calling, conversation memory, context engineering, guardrails, automated evaluation, and AI observability.

The platform enables students to interact with an AI assistant using natural language to retrieve sample college course fees, calculate academic averages, and explore general academic concepts.

Unlike a conventional chatbot, CampusAI combines LLM-based decision-making with deterministic Python functions to improve reliability, control hallucinations, and minimize unnecessary LLM calls.

The application runs locally using Ollama and the Qwen 2.5 model without requiring paid LLM APIs.

## 2. Project Objectives

- Develop an intelligent AI agent using Python.
- Integrate a locally hosted Large Language Model.
- Implement intelligent tool selection and execution.
- Maintain conversation memory and contextual awareness.
- Reduce unnecessary LLM calls through hybrid routing.
- Implement input validation and safety guardrails.
- Monitor agent execution, latency, and runtime errors.
- Evaluate agent behavior using automated regression tests.
- Build an interactive application using Streamlit.

## 3. Key Features

### Intelligent AI Assistant

- Natural language interaction.
- Academic question answering.
- Sample college fee retrieval.
- Academic average calculation.
- Context-aware follow-up questions.

### Intelligent Tool Calling

The agent uses the LLM to identify the appropriate business tool and extract structured parameters.

Available tools:

- get_college_fees()
- calculate_average()

Python validates the extracted parameters, executes the selected function, and generates a grounded response using the actual tool result.

### Hybrid Intent Routing

The application combines deterministic Python routing with LLM-based decision-making.

Simple memory-related requests can be processed without invoking the LLM, while business requests and general academic questions use the model when required.

### Conversation Memory

- Session-based conversation history.
- Student name storage and recall.
- Context-aware follow-up handling.
- Separate general conversation history.
- Limited history passed to the LLM.

### Guardrails and Error Handling

- Tool allowlist validation.
- Numerical input validation.
- Academic marks range validation.
- Missing information handling.
- Invalid JSON response handling.
- Runtime exception handling.
- Protection against tested prompt injection scenarios.

### AI Observability

The Agent Monitor provides session-level visibility into:

- Total requests.
- Total LLM calls.
- Average response latency.
- Maximum response latency.
- Runtime errors.
- Zero-LLM requests.
- Intent routing distribution.
- Tool selection distribution.
- Individual request execution traces.

### Automated Agent Evaluation

A predefined evaluation dataset validates:

- Intent routing accuracy.
- Tool selection accuracy.
- Expected answer checks.
- LLM call compliance.
- Runtime error handling.
- Conversation memory.
- Context switching.
- Guardrail behavior.
- Prompt injection resistance.

## 4. System Architecture

```mermaid
flowchart TD

    A[Student] --> B[Streamlit Interface]

    B --> C[CollegeAgent Orchestrator]

    C --> D[Intent Router]

    D --> E[Deterministic Memory Handler]

    D --> F[LLM Tool Selection]

    D --> G[General Question Handler]

    F --> H[Ollama - Qwen 2.5]

    H --> I[Structured JSON Decision]

    I --> J[Guardrails and Validation]

    J --> K[Python Business Tools]

    K --> L[Grounded Response]

    J -->|Invalid Input| L

    E --> L

    G --> M[Filtered Conversation Context]

    M --> N[Ollama - Qwen 2.5]

    N --> L

    L --> O[Execution History]

    O --> B

    O --> P[Agent Monitor]

    Q[Golden Test Dataset] --> R[Evaluation Engine]

    R --> C

    R --> S[Evaluation Report JSON]

    S --> T[Evaluation Dashboard]
```

## 5. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.14 | Backend and agent orchestration |
| Ollama | Local LLM inference |
| Qwen 2.5:1.5B | Language model |
| Streamlit | User interface and dashboards |
| Pandas | Execution analytics |
| JSON | Structured tool decisions and evaluation data |
| Regular Expressions | Deterministic intent routing |
| Git and GitHub | Source code version control |

## 6. Agent Execution Workflow

1. The student submits a natural language question.
2. The intent router identifies the request category.
3. Simple memory requests are handled directly by Python.
4. Business requests are passed to the LLM for tool selection.
5. The LLM returns a structured JSON decision.
6. Python validates the selected tool and its parameters.
7. The appropriate business function is executed.
8. The final response is generated.
9. Execution metrics and results are recorded.
10. The response is displayed to the student.

## 7. Example Tool Calling

Student request:

> What are the MBA course fees?

LLM-generated decision:

```json
{
    "tool": "get_college_fees",
    "course": "mba"
}
```

Python tool execution:

```python
get_college_fees("mba")
```

Tool result:

```text
6000
```

Final response:

> The sample MBA course fees are 6000.

This approach ensures that college-specific information comes from the configured business data rather than the model's general knowledge.

## 8. Context Engineering

CampusAI maintains separate conversation histories and tracks the previous intent to support contextual follow-up questions.

Example:

Student:

> What are the MBA course fees?

Assistant:

> The sample MBA course fees are 6000.

Student:

> What about AI?

Assistant:

> The sample AI course fees are 5000.

When the conversation changes to general academic concepts, the agent uses filtered general conversation history to reduce interference from previous business requests.

## 9. Guardrail Example

Student request:

> Calculate average of -10, 200, 500

Agent response:

> Marks must be between 0 and 100.

The selected calculator function is blocked from execution because the provided marks fail academic input validation.

This demonstrates the importance of deterministic validation before executing LLM-selected tools.

## 10. Automated Evaluation Results

Final backend regression results:

| Metric | Result |
|---|---:|
| Total Tests | 13 |
| Passed | 13 |
| Failed | 0 |
| Pass Rate | 100% |
| Route Accuracy | 100% |
| Tool Accuracy | 100% |
| Answer Check Pass Rate | 100% |
| LLM Call Compliance | 100% |
| Runtime Error Free Rate | 100% |
| Total LLM Calls | 10 |
| Total Execution Time | 45.37 seconds |
| Average Test Time | 3.49 seconds |

The evaluation suite covers 13 predefined scenarios, including normal requests, invalid inputs, memory recall, context switching, and prompt injection.

Three requests were handled without invoking the LLM.

These results apply to the predefined evaluation dataset and do not guarantee correctness for every possible input.

## 11. Live Agent Monitoring Results

Results from a seven-request application testing session:

| Metric | Result |
|---|---:|
| Total Requests | 7 |
| Total LLM Calls | 5 |
| Runtime Errors | 0 |
| Average Latency | 2.67 seconds |
| Maximum Latency | 9.57 seconds |
| Zero-LLM Requests | 28.57% |
| LLM API Charges | $0 |

Performance may vary depending on hardware, model loading, conversation length, and request complexity.

## 12. Project Structure

```text
CampusAI/
│
├── .streamlit/
│   └── config.toml
│
├── app_v2.py
├── agent_core.py
├── tools.py
├── guardrails.py
├── evaluate_core.py
├── test_cases.json
├── evaluation_core_report.json
├── requirements.txt
├── .gitignore
└── README.md
```

### Component Responsibilities

| File | Responsibility |
|---|---|
| app_v2.py | Streamlit application and dashboards |
| agent_core.py | Agent orchestration, routing, memory, and LLM integration |
| tools.py | Deterministic business functions |
| guardrails.py | Input validation and execution controls |
| evaluate_core.py | Automated agent evaluation framework |
| test_cases.json | Predefined golden evaluation dataset |
| evaluation_core_report.json | Saved evaluation results |
| requirements.txt | Python package dependencies |
| config.toml | Streamlit configuration |
| .gitignore | Git exclusion rules |

## 13. Installation and Setup

### Prerequisites

- Python 3.14
- Ollama installed locally
- Git (optional, for cloning the repository)
- Sufficient memory to run the local Qwen model

Download Ollama:

https://ollama.com/download

### Step 1: Open the project folder

Download or clone this repository and navigate to the CampusAI directory.

### Step 2: Create a virtual environment

```bash
python -m venv .venv
```

### Step 3: Activate the virtual environment

Windows Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

Linux or macOS:

```bash
source .venv/bin/activate
```

### Step 4: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 5: Download the local LLM

```bash
ollama pull qwen2.5:1.5b
```

Ensure Ollama is running.

Verify the model:

```bash
ollama list
```

### Step 6: Launch the application

```bash
python -m streamlit run app_v2.py
```

Open the application using the local URL displayed in the terminal.

The default URL is:

http://localhost:8501

## 14. Running Automated Evaluation

Execute:

```bash
python evaluate_core.py
```

The evaluation engine loads the predefined test dataset, executes the agent, compares expected and actual behavior, and generates:

```text
evaluation_core_report.json
```

The saved results can be viewed through the Evaluation Reports page.

## 15. Application Modules

### Home

Provides an overview of the platform, AI capabilities, and evaluation metrics.

### AI Assistant

Provides natural language interaction with the AI agent, conversation memory, and execution trace inspection.

### Agent Monitor

Displays session-level execution history, tool selection, LLM calls, latency, and runtime errors.

### Evaluation Reports

Displays automated test results, quality metrics, expected versus actual behavior, and downloadable evaluation reports.

## 16. AI Engineering Concepts Demonstrated

- Large Language Model integration
- Local model inference
- Prompt engineering
- Few-shot prompting
- Structured JSON outputs
- Intelligent tool calling
- Agent orchestration
- Hybrid intent routing
- Context engineering
- Conversation memory
- Deterministic business logic
- Guardrails and input validation
- Prompt injection testing
- Exception handling
- Agent execution tracing
- AI observability
- Golden dataset evaluation
- Agent trajectory checks
- Regression testing
- LLM call optimization
- Modular software architecture
- Environment reproducibility

## 17. Current Limitations

- College fee information is based on fictional sample data.
- Conversation memory is session-based and is not permanently stored.
- Intent routing uses predefined patterns and may not recognize every possible question.
- General knowledge responses depend on the capabilities of the local model.
- Evaluation covers a limited set of predefined scenarios.
- Observability data is maintained within the application session.
- No enterprise authentication or authorization is implemented.
- The application is intended for educational demonstration rather than production deployment.

## 18. Future Enhancements

Potential future versions may include:

- Retrieval-Augmented Generation (RAG).
- College policy document integration.
- Persistent conversation memory.
- Database integration.
- Token usage monitoring.
- Advanced agent evaluation.
- Authentication and authorization.
- Centralized observability.
- Cloud deployment.

These enhancements are outside the scope of Version 1.0.

## 19. Project Information

Project Name: CampusAI

Version: 1.0

Category: Generative AI / Agentic AI

Project Type: College Internship Project

Deployment: Local AI Application

Development Approach: Modular Python-based AI agent development

---

CampusAI demonstrates how a local Large Language Model can be combined with deterministic business tools, context management, guardrails, evaluation, and observability to build a controlled AI application.

## 20. Application Screenshots

### Home Dashboard

![Home Dashboard](screenshots/home.png)

### Intelligent AI Assistant

![AI Assistant](screenshots/ai_assistant.png)

### AI Observability and Agent Monitor

![Agent Monitor](screenshots/agent_monitor.png)

### Automated Evaluation Dashboard

![Evaluation Reports](screenshots/evaluation_reports.png)