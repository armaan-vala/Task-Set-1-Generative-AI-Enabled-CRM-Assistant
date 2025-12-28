import json
import re

def clean_and_parse_json(llm_response_text: str):
    """
    Cleans the LLM output to remove markdown code blocks and parses JSON.
    """
    try:
        # Step 1: Remove ```json and ``` if present
        clean_text = re.sub(r"```json\s*", "", llm_response_text)
        clean_text = re.sub(r"```", "", clean_text)
        
        # Step 2: Strip whitespace
        clean_text = clean_text.strip()
        
        # Step 3: Parse
        return json.loads(clean_text)
        
    except json.JSONDecodeError as e:
        # Fallback logging (in real app) or raise error
        print(f"JSON Parsing Failed. Raw text: {llm_response_text}")
        raise ValueError("AI returned invalid JSON structure.")