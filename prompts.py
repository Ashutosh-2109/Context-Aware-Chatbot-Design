def build_prompt(short_mem, long_mem, user_input):
    return f"""
You are a context-aware chatbot.

Relevant past context:
{long_mem}

Recent conversation:
{short_mem}

User query:
{user_input}

Give a coherent response.
"""
