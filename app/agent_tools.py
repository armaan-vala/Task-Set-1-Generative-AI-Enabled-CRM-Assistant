# app/agent_tools.py

def send_followup_email(lead_id: str):
    return f"📧 Email sent to lead {lead_id} reminding them to reply."

def schedule_call(lead_id: str):
    return f"📞 Call scheduled for lead {lead_id} in calendar."

def mark_lead_cold(lead_id: str):
    return f"❄️ Lead {lead_id} marked as COLD (Archived)."

def notify_manager(lead_id: str):
    return f"👨‍💼 Manager notified about escalation for lead {lead_id}."

# Mapping: String se Function connect karne ke liye
tool_map = {
    "send_followup_email": send_followup_email,
    "schedule_call": schedule_call,
    "mark_lead_cold": mark_lead_cold,
    "notify_manager": notify_manager
}