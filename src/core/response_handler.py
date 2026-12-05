# =====================================
# GEAR 5 AI
# Response Handler
# =====================================

from src.core.audit_logger import log_unanswered


def generate_response(user_input):

    message = user_input.lower().strip()

    if message in ["hello", "hi", "hey"]:
        return "Hello! GEAR 5 AI is ready."

    elif "your name" in message or "do you have a name" in message:
        return "I am GEAR 5 AI, your personal assistant."

    elif "how are you" in message:
        return "All systems are operational."

    elif "cybersecurity" in message:
        return (
            "Cybersecurity is the practice of protecting "
            "systems, networks, and information from threats."
        )

    elif message in ["help", "commands"]:
        return (
            "Available commands:\n"
            "- hello\n"
            "- your name\n"
            "- how are you\n"
            "- cybersecurity\n"
            "- exit"
        )

    else:
        log_unanswered(user_input)

        return (
            "I'm still learning. "
            "I've recorded this question for review."
        )
