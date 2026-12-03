# =====================================
# GEAR 5 AI
# Personal AI Assistant
# =====================================

def start_assistant():

    print("=" * 40)
    print("          GEAR 5 AI")
    print("     PERSONAL AI ASSISTANT")
    print("=" * 40)

    print("\nGEAR 5 AI: System initialized.")
    print("GEAR 5 AI: Awaiting instructions.")

    while True:

        user_input = input("\nYOU: ")

        if user_input.lower() == "exit":
            print("GEAR 5 AI: Shutting down. Goodbye!")
            break

        print(f"GEAR 5 AI: You said: {user_input}")


if __name__ == "__main__":
    start_assistant()
