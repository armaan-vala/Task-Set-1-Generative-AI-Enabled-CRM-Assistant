# AI-Powered CRM Assistant & Decision Engine

This project is an AI-driven CRM solution built with **FastAPI** and **Groq**. It automates lead analysis and decision-making for sales teams.

## 🚀 Features

### Task 1: Generative AI Lead Assistant
- **Input:** Raw lead data (text).
- **AI Logic:** Extracts intent, scores the lead, and suggests next actions.
- **Output:** Structured JSON ready for CRM database.

### Task 2: Agentic Decision Engine
- **Input:** Lead history (activity logs, scores).
- **Agentic Logic:** Reasons based on rules (e.g., "If high score but no contact -> Call").
- **Tools:** Automatically executes Python functions (Mock Tools: Send Email, Schedule Call).

## 🛠️ Tech Stack
- **Language:** Python 3.9+
- **API Framework:** FastAPI
- **LLM Engine:** Groq (Llama-3.3-70b)
- **Validation:** Pydantic
- **Formatting:** JSON (Strict Mode)

## 📂 Project Structure

```

crm_project/
├── main.py              # FastAPI Entry Point
├── requirements.txt     # Dependencies
├── .env                 # API Keys
└── app/
├── services.py      # LLM Logic for Task 1
├── agent_service.py # Agent Logic for Task 2 
├── agent_tools.py   # Tool Definitions (Email, Call, etc.) / Functions 
├── schemas.py       # Pydantic Models / Data Shapes  
├── prompts.py       # System Instructions / Instructions
└── utils.py         # JSON Parsing Utilities

```

## ⚙️ How to Run

1. **Clone the Repository**
```
git clone https://github.com/armaan-vala/Task-Set-1-Generative-AI-Enabled-CRM-Assistant
cd crm_project
```

2. **Install Dependencies**
```bash
pip install -r requirements.txt
```


3. **Setup Environment**
Create a `.env` file and add your Groq API Key:
```env
GROQ_API_KEY=your_key_here
```


4. **Run the Server**
```bash
uvicorn main:app --reload
```


5. **Test via Swagger UI**
Open `http://127.0.0.1:8000/docs` in your browser.
* Use `/analyze-lead` for Task 1.
* Use `/agent-decision` for Task 2.

## 📂 Memory (simple JSON store)
The system automatically logs all agent interactions, decisions, and tool outputs locally.

- **File:** `history.json` 
```
{
        "lead_id": "L1024",
        "input_context": {
            "lead_id": "L1024",
            "lead_stage": "Contacted",
            "days_since_last_activity": 5,
            "email_replied": false,
            "call_attempts": 2,
            "lead_score": "High"
        },
        "ai_decision": {
            "decision": "Send a follow-up email to the lead",
            "reason": "The lead has not replied to the previous email and it has been more than 3 days since the last activity",
            "action_taken": "send_followup_email"
        },
        "tool_output": "📧 Email sent to lead L1024 reminding them to reply.",
        "timestamp": "2025-12-28 18:16:59"
    },
```
  
**Note:** You can open this file to review past decisions without setting up a database.
