from collections import deque

short_term_memory = deque(maxlen=6)
long_term_memory = []

def add_to_short_memory(user, bot):
    short_term_memory.append(f"User: {user}")
    short_term_memory.append(f"Bot: {bot}")

def get_short_memory():
    return "\n".join(short_term_memory)

def add_to_long_memory(text):
    long_term_memory.append(text)

def get_long_memory():
    return long_term_memory
