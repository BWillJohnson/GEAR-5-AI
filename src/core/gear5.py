# =====================================
# GEAR 5 AI
# Core Assistant Controller
# =====================================

from src.config import ASSISTANT_NAME, VERSION
from src.core.response_handler import generate_response


class Gear5Assistant:

    def __init__(self):
        self.name = ASSISTANT_NAME
        self.version = VERSION
        self.running = False

    def start(self):
        self.running = True

        print(f"\n{self.name} v{self.version}")
        print("System initialized successfully.")
        print("Awaiting instructions...")

    def process_input(self, user_input):

        if not user_input.strip():
            return "Please enter an instruction."

        response = generate_response(user_input)

        return response

    def shutdown(self):
        self.running = False
        print(f"{self.name}: Shutting down safely.")
