from pydantic import BaseModel, Field

# --- Task 1: Agent Schemas ---

# Input Schema 
class LeadInput(BaseModel):
    lead_name: str
    email: str | None = None
    company: str | None = None
    message: str
    source: str | None = None

# Output Schema 
class LeadAnalysis(BaseModel):
    lead_summary: str = Field(..., description="Short summary of the lead")
    lead_score: str = Field(..., description="High, Medium, or Low")
    customer_intent: str = Field(..., description="What the customer actually wants")
    recommended_next_action: str = Field(..., description="Action for sales team")
    priority: str = Field(..., description="Urgency level")


# --- Task 2: Agent Schemas ---

# Input Schema 
class AgentInput(BaseModel):
    lead_id: str
    lead_stage: str
    days_since_last_activity: int
    email_replied: bool
    call_attempts: int
    lead_score: str

# Output Schema 
class AgentDecision(BaseModel):
    decision: str = Field(..., description="The decision made (e.g., 'Schedule follow-up call')")
    reason: str = Field(..., description="Reasoning behind the decision")
    action_taken: str = Field(..., description="The exact function name to call (e.g., 'schedule_call')")