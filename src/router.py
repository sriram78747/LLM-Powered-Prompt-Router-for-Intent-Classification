from .llm_client import LLMClient
from .prompts import EXPERT_PROMPTS, CLASSIFIER_PROMPT, CLARIFICATION_PROMPT
from typing import Dict, Any

class RouterService:
    def __init__(self):
        self.llm_client = LLMClient()

    def classify_intent(self, message: str) -> Dict[str, Any]:
        """
        Classifies the user's intent using a lightweight LLM call.
        """
        return self.llm_client.get_structured_json(CLASSIFIER_PROMPT, message)

    def route_and_respond(self, message: str, classification: Dict[str, Any]) -> str:
        """
        Routes the message to the appropriate expert or asks for clarification.
        """
        intent = classification.get("intent", "unclear")
        confidence = classification.get("confidence", 0.0)

        # Implementation of confidence threshold (optional but good practice)
        if confidence < 0.6 or intent == "unclear":
            return CLARIFICATION_PROMPT

        expert_prompt = EXPERT_PROMPTS.get(intent)
        if not expert_prompt:
            return CLARIFICATION_PROMPT

        # Detailed LLM call with specialized prompt
        # Using a more capable model for response generation could be an option, 
        # but we'll stick to the default for now.
        return self.llm_client.call(expert_prompt, message)
