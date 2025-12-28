import os
import json
from datetime import datetime
from groq import Groq
from dotenv import load_dotenv
from app.prompts import AGENT_SYSTEM_PROMPT
from app.utils import clean_and_parse_json
from app.schemas import AgentInput, AgentDecision
from app.agent_tools import tool_map

# --- STEP 1: Purana import hata diya, ab hum direct yahin save karenge ---
# from app.memory import save_interaction (Removed)

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL_NAME = "llama-3.3-70b-versatile"
MAX_RETRIES = 3

# --- STEP 2: Helper Function yahi add kar diya ---
def save_to_history(log_data):
    """
    Saves the agent interaction directly to history.json in the root folder.
    """
    # Root folder mein file ka path set kiya
    file_path = os.path.abspath("history.json") 
    history = []

    # Old data read karo
    if os.path.exists(file_path):
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                if content:
                    history = json.loads(content)
        except json.JSONDecodeError:
            history = []

    # Timestamp add karo
    if isinstance(log_data, dict):
        log_data['timestamp'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # List mein append karo
    history.append(log_data)

    # Wapas save kar do
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(history, f, indent=4, ensure_ascii=False)
    
    print(f"📝 Log saved to history.json for Lead ID: {log_data.get('lead_id', 'Unknown')}")


def run_agent_service(lead_data: AgentInput):
    """
    1. Reason: Ask LLM what to do.
    2. Act: Execute the chosen Python function.
    3. Save: Log everything to JSON file.
    """
    lead_dict = lead_data.model_dump()
    decision_obj = None
    last_error = None

    # --- RETRY LOOP ---
    for attempt in range(MAX_RETRIES):
        try:
            completion = client.chat.completions.create(
                model=MODEL_NAME,
                messages=[
                    {"role": "system", "content": AGENT_SYSTEM_PROMPT},
                    {"role": "user", "content": f"Lead Status:\n{lead_dict}"}
                ],
                temperature=0.1, 
                response_format={"type": "json_object"}
            )
            
            response_text = completion.choices[0].message.content
            parsed_decision = clean_and_parse_json(response_text)
            
            decision_obj = AgentDecision(**parsed_decision)
            break # Success
            
        except Exception as e:
            last_error = e
            continue 

    if decision_obj is None:
        raise RuntimeError(f"Agent failed after {MAX_RETRIES} attempts. Error: {str(last_error)}")

    # --- EXECUTION ---
    action_name = decision_obj.action_taken
    
    if action_name in tool_map:
        execution_result = tool_map[action_name](lead_data.lead_id)
    else:
        execution_result = f"Error: Tool '{action_name}' not found."

    # --- STEP 3: Create Log Data & Save ---
    # Hum ek structured log banayenge jisme sab kuch ho
    log_entry = {
        "lead_id": lead_data.lead_id,
        "input_context": lead_dict,
        "ai_decision": decision_obj.model_dump(),
        "tool_output": execution_result
    }

    # Yahan call kiya naya function
    save_to_history(log_entry)

    # Return Result
    return {
        "ai_decision": decision_obj.model_dump(),
        "execution_result": execution_result
    }

# import os
# from groq import Groq
# from dotenv import load_dotenv
# from app.prompts import AGENT_SYSTEM_PROMPT
# from app.utils import clean_and_parse_json
# from app.schemas import AgentInput, AgentDecision
# from app.agent_tools import tool_map
# from app.memory import save_interaction

# load_dotenv()
# client = Groq(api_key=os.getenv("GROQ_API_KEY"))
# MODEL_NAME = "llama-3.3-70b-versatile"

# # Configuration
# MAX_RETRIES = 3  # Background mein 3 baar koshish karega

# def run_agent_service(lead_data: AgentInput):
#     """
#     1. Reason: Ask LLM what to do (with Silent Retry Logic).
#     2. Act: Execute the chosen Python function.
#     """
#     lead_dict = lead_data.model_dump()
#     decision_obj = None
#     last_error = None

#     # --- RETRY LOOP (Background Logic) ---
#     for attempt in range(MAX_RETRIES):
#         try:
#             # Step 1: Ask LLM
#             # Hum temperature thoda sa badha rahe hain (0.1) taaki agar pehli baar
#             # galat format aaye, toh agli baar wo thoda alag try kare.
#             completion = client.chat.completions.create(
#                 model=MODEL_NAME,
#                 messages=[
#                     {"role": "system", "content": AGENT_SYSTEM_PROMPT},
#                     {"role": "user", "content": f"Lead Status:\n{lead_dict}"}
#                 ],
#                 temperature=0.1, 
#                 response_format={"type": "json_object"}
#             )
            
#             response_text = completion.choices[0].message.content
#             parsed_decision = clean_and_parse_json(response_text)
            
#             # Step 2: Validate Decision Schema
#             # Agar ye fail hua, toh except block mein jayega aur retry karega
#             decision_obj = AgentDecision(**parsed_decision)
            
#             # Agar sab sahi raha, loop tod do
#             break
            
#         except Exception as e:
#             last_error = e
#             continue  # Agla attempt try karo

#     # Agar loop khatam hone ke baad bhi decision nahi mila, to error raise karo
#     if decision_obj is None:
#         raise RuntimeError(f"Agent failed after {MAX_RETRIES} attempts. Error: {str(last_error)}")

#     # --- EXECUTION (Output Logic - Same as before) ---
#     action_name = decision_obj.action_taken
    
#     if action_name in tool_map:
#         # Actual python function call
#         execution_result = tool_map[action_name](lead_data.lead_id)
#         save_interaction(lead_data.lead_id, decision_obj.model_dump())
#     else:
#         execution_result = f"Error: Tool '{action_name}' not found."

#     # Return exactly the format you wanted
#     return {
#         "ai_decision": decision_obj.model_dump(),
#         "execution_result": execution_result
#     }