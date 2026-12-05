# =====================================
# GEAR 5 AI
# Audit Logger
# =====================================

from datetime import datetime
from pathlib import Path


LOG_DIRECTORY = Path("logs")

LOG_DIRECTORY.mkdir(exist_ok=True)

CURRENT_DATE = datetime.now().strftime("%Y-%m-%d")

ACTIVITY_LOG = LOG_DIRECTORY / f"gear5_{CURRENT_DATE}.log"

UNANSWERED_LOG = LOG_DIRECTORY / f"unanswered_{CURRENT_DATE}.log"


def log_event(event):

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with ACTIVITY_LOG.open("a", encoding="utf-8") as file:
        file.write(f"[{timestamp}] {event}\n")


def log_unanswered(question):

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with UNANSWERED_LOG.open("a", encoding="utf-8") as file:
        file.write(f"[{timestamp}] Question: {question}\n")
