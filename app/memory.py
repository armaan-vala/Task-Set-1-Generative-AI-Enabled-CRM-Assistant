import json
import os
from datetime import datetime

# 1. FIX PATH: Ye logic file ko 'main.py' ke bagal mein banayega
# __file__ = app/memory.py
# dirname  = app/
# dirname 2 = project_root/
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_FILE = os.path.join(BASE_DIR, "history.json")

def init_db():
    """Agar file nahi hai, to empty create karo"""
    if not os.path.exists(DB_FILE):
        print(f"📁 Creating new DB file at: {DB_FILE}") # Debug Print
        with open(DB_FILE, 'w') as f:
            json.dump([], f)

def save_interaction(lead_id: str, decision: dict):
    """Data save karne ka function"""
    # Debug print taaki pata chale function call hua
    print(f"📝 Attempting to save to: {DB_FILE}") 
    
    init_db() 
    
    history_data = []
    
    # Read Logic
    try:
        if os.path.exists(DB_FILE) and os.path.getsize(DB_FILE) > 0:
            with open(DB_FILE, 'r') as f:
                history_data = json.load(f)
    except Exception as e:
        print(f"⚠️ Error reading file: {e}")
        history_data = []
    
    # Append Logic
    new_entry = {
        "lead_id": lead_id,
        "action_taken": decision.get('action_taken'),
        "reason": decision.get('reason') or decision.get('decision'),
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    history_data.append(new_entry)
    
    # Write Logic
    with open(DB_FILE, 'w') as f:
        json.dump(history_data, f, indent=4)
    
    print(f"✅ SUCCESSFULLY SAVED! Total Records: {len(history_data)}")