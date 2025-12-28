from fastapi import FastAPI, HTTPException
from app.schemas import LeadInput, LeadAnalysis, AgentInput
from app.schemas import LeadInput, LeadAnalysis
from app.services import analyze_lead_service
from app.agent_service import run_agent_service

app = FastAPI(
    title="AI CRM Assistant",
    description="Generative AI API to analyze sales leads.",
    version="1.0.0"
)

@app.get("/")
def home():
    return {"message": "CRM AI Assistant is Running! Use /analyze-lead endpoint."}

@app.post("/analyze-lead", response_model=LeadAnalysis)
def analyze_lead(lead: LeadInput):
    """
    Endpoint to process raw lead data and return structured CRM insights.
    """
    try:
        # Call the service logic
        result = analyze_lead_service(lead)
        return result
    
    except ValueError as ve:
        # Handle bad JSON or data issues
        raise HTTPException(status_code=422, detail=str(ve))
    except RuntimeError as re:
        # Handle AI/Server errors
        raise HTTPException(status_code=500, detail=str(re))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal Server Error")
    

# --- Naya Endpoint for Task 2 ---
@app.post("/agent-decision")
def agent_decision(lead: AgentInput):
    """
    Agent endpoint: Decides logic and executes tools.
    """
    try:
        result = run_agent_service(lead)
        return result
    except RuntimeError as re:
        raise HTTPException(status_code=500, detail=str(re))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal Server Error")