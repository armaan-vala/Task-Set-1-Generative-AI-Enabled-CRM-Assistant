from app.memory import save_interaction

print("Testing Memory Module...")
dummy_decision = {
    "action_taken": "test_action",
    "reason": "Just testing file creation"
}

# Ye function call karega aur file banayega
save_interaction("TEST_USER_001", dummy_decision)