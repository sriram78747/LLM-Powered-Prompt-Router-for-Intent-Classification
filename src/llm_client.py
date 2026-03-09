import os
from litellm import completion
from typing import List, Dict, Any, Optional
import json

class LLMClient:
    def __init__(self, model: str = "gpt-4o-mini"):
        """
        Initialize the LLM client.
        Defaults to gpt-4o-mini for cost efficiency in classification.
        """
        self.model = model

    def call(self, system_prompt: str, user_message: str, json_mode: bool = False) -> str:
        """
        Make a call to the LLM.
        """
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message}
        ]
        
        response_format = {"type": "json_object"} if json_mode else None
        
        try:
            response = completion(
                model=self.model,
                messages=messages,
                response_format=response_format
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"Error calling LLM: {e}")
            raise e

    def get_structured_json(self, system_prompt: str, user_message: str) -> Dict[str, Any]:
        """
        Wrapper to get structured JSON output and handle parsing/errors.
        """
        try:
            raw_response = self.call(system_prompt, user_message, json_mode=True)
            return json.loads(raw_response)
        except Exception as e:
            print(f"Error parsing JSON response: {e}")
            return {"intent": "unclear", "confidence": 0.0}
