# Autonomous AI Document Generation Agent

**Python AI Engineer – 60-Minute Build Challenge Submission**

## 📌 Overview
This project is an autonomous AI agent exposed via a FastAPI endpoint. It accepts natural language requests, autonomously generates a structured execution plan, drafts a business document, performs a self-reflection/critique pass, executes targeted revisions, and outputs a formatted Microsoft Word (`.docx`) file.

The system is built with a strict **Domain-Driven Layered Architecture** to ensure clean separation of concerns, robust type validation, and provider-independent LLM orchestration.

## 🏗️ Architecture & Core Principles
The codebase is structured to reflect production-grade software engineering fundamentals:
- **API Layer (`/api`):** FastAPI routing and strict Pydantic payload validation.
- **Application Layer (`/application`):** The `AgentOrchestrator` manages state transitions linearly without containing business logic.
- **Domain Layer (`/domain`):** Provider-agnostic AI logic (`Planner`, `ContentGenerator`, `Reviewer`).
- **Infrastructure Layer (`/infrastructure`):** External integrations (Gemini API wrapper, `.docx` rendering, structured logging).

## 🚀 The Engineering Improvement: Autonomous Reflection
As per the assignment requirements, this system implements **Reflection / Self-Check**. 

**How it works:** After the initial document draft is generated, a secondary prompt (`Reviewer`) autonomously evaluates the text against the original user prompt. It checks for missing implicit requirements, logical consistency, and tone. If the draft fails this evaluation, it outputs specific critical feedback and triggers a single, targeted **Revision** pass to fix the document before rendering.

**Why I chose it:** Reflection is a highly impactful agentic pattern. It demonstrates advanced reasoning (criticism and iterative improvement) without the massive overhead, latency, and instability often associated with complex multi-agent frameworks, making it perfect for a deterministic business tool.

## ⚖️ Engineering Trade-off: Single-Agent vs. Multi-Agent
This system relies on a **Single-Agent pipeline with linear state transitions** rather than a multi-agent conversational swarm. 
* **Trade-off:** We trade the theoretical flexibility of multi-agent negotiation for **speed, deterministic reliability, and debugging simplicity**. 
* **Justification:** In automated document generation, predictable state flow (Plan -> Draft -> Review -> Render) ensures the system rarely gets stuck in infinite loops, honors token limits, and executes reliably within a 60-minute build constraint.

---

## 🛠️ Setup & Installation

### 1. Prerequisites
- Python 3.10+
- A Google GenAI API Key

### 2. Environment Setup
Clone the repository and create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate
```

Install the dependencies:
```bash
pip install -r requirements.txt
```

### 3. Configuration
Create a `.env` file in the `app/` directory and add your Gemini API key:
```env
GEMINI_API_KEY="your_api_key_here"
```

### 4. Running the Server
Navigate to the application directory and start the Uvicorn server:
```bash
cd app
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```
The API will be live at: `http://0.0.0.0:8000/agent`

---

## 🧪 Testing the Agent

You can test the autonomous capabilities using the following `curl` commands. Watch the terminal logs to see the agent's internal planning and reflection process in real-time.

### Test Case 1: Standard Business Request
Tests the agent's ability to handle standard operational workflows.
```bash
curl -X POST "[http://0.0.0.0:8000/agent](http://0.0.0.0:8000/agent)" \
     -H "Content-Type: application/json" \
     -d '{"request": "Create a clear project proposal for an AI-powered inventory management system with standard sections."}'
```

### Test Case 2: Complex / Ambiguous Request
Tests the agent's ability to make logical assumptions, map out its own execution plan, and navigate conflicting stakeholder requirements.
```bash
curl -X POST "[http://0.0.0.0:8000/agent](http://0.0.0.0:8000/agent)" \
     -H "Content-Type: application/json" \
     -d '{"request": "We need some kind of document for an internal automation tool. It needs to handle data scaling but there are conflicting requirements between the DevOps team wanting low cost and the ML team wanting high performance. Figure out what document type this should be, make necessary assumptions, and generate it."}'
```

*Outputs will be saved in the `app/generated/` directory.*