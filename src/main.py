# =====================================
# GEAR 5 AI
# Main Application
# =====================================

from src.core.gear5 import Gear5Assistant
from src.core.audit_logger import log_event


def start_assistant():

    assistant = Gear5Assistant()

    assistant.start()
    log_event("SYSTEM STARTED")

    while assistant.running:

        try:
            user_input = input("\nYOU: ").strip()

            if not user_input:
                continue

            log_event(f"USER INPUT: {user_input}")

            if user_input.lower() == "exit":
                log_event("SYSTEM SHUTDOWN REQUESTED")
                assistant.shutdown()
                log_event("SYSTEM STOPPED")
                break

            response = assistant.process_input(user_input)

            print(f"\n{assistant.name}: {response}")

            log_event(f"ASSISTANT RESPONSE: {response}")

        except KeyboardInterrupt:
            print("\n")
            log_event("SYSTEM INTERRUPTED BY USER")
            assistant.shutdown()
            log_event("SYSTEM STOPPED")
            break


if __name__ == "__main__":
    start_assistant()

