import os
from groq import Groq 
from dotenv import load_dotenv
from app.prompts import SYSTEM_PROMPT
from app.utils import clean_and_parse_json
from app.schemas import LeadInput, LeadAnalysis

# Load API Key
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file")

# Initialize Groq Client
client = Groq(api_key=api_key)

# Model Choice: llama-3.3-70b-versatile (Best balance of speed and logic)
MODEL_NAME = "llama-3.3-70b-versatile"

def analyze_lead_service(lead_data: LeadInput) -> LeadAnalysis:
    try:
        # 1. Convert input to dict
        lead_dict = lead_data.model_dump()
        
        # 2. Call Groq API
        completion = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "system", 
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user", 
                    "content": f"Input:\n{lead_dict}"
                }
            ],
            temperature=0,  # 0 so output stays consistent
            response_format={"type": "json_object"} 
        )
        
        response_text = completion.choices[0].message.content
        
        if not response_text:
            raise ValueError("Empty response from AI")

        parsed_data = clean_and_parse_json(response_text)
        
        # 4. Validate output
        return LeadAnalysis(**parsed_data)

    except Exception as e:
        # Detailed error logging
        raise RuntimeError(f"Groq Analysis failed: {str(e)}")