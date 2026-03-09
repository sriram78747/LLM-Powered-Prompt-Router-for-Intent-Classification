import json
import os
from datetime import datetime

class RouteLogger:
    def __init__(self, log_file: str = "route_log.jsonl"):
        self.log_file = log_file

    def log(self, intent: str, confidence: float, user_message: str, final_response: str):
        """
        Logs a single routing decision to a JSONL file.
        """
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "intent": intent,
            "confidence": confidence,
            "user_message": user_message,
            "final_response": final_response
        }
        
        with open(self.log_file, "a", encoding="utf-8") as f:
            f.write(json.dumps(log_entry) + "\n")
