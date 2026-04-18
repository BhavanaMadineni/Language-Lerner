conversations = {}

def get_history(coversation_id):
    return conversations.get(coversation_id, [])

def add_message(conversation_id, role, content):
    if conversation_id not in conversations:
        conversations[conversation_id] = []

    conversations[conversation_id].append({
        "role":role,
        "content":content
    })

def trim_history(history, max_messages=10):
    return history[-max_messages:]    