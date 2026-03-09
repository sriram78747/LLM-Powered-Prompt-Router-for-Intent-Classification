import sys
import os
from unittest.mock import MagicMock, patch
import json

# Add src to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), 'src')))

from src.router import RouterService
from src.logger import RouteLogger

def test_mock_routing():
    print("Running Mock Routing Tests...")
    
    with patch('src.llm_client.completion') as mock_completion:
        router = RouterService()
        logger = RouteLogger("mock_route_log.jsonl")

        # Test Case 1: Successful Code Intent
        mock_completion.return_value.choices = [MagicMock(message=MagicMock(content=json.dumps({"intent": "code", "confidence": 0.95})))]
        classification = router.classify_intent("how to sort in python")
        
        # Mock second call for response
        mock_completion.return_value.choices = [MagicMock(message=MagicMock(content="Here is how you sort in python..."))]
        response = router.route_and_respond("how to sort in python", classification)
        
        print(f"Success Case: Intent={classification['intent']}, Response Preview='{response[:20]}'")
        assert classification['intent'] == "code"
        assert "sort" in response

        # Test Case 2: Malformed JSON (Error Handling)
        mock_completion.return_value.choices = [MagicMock(message=MagicMock(content="Not a JSON string"))]
        classification = router.classify_intent("something weird")
        print(f"Error Case (Malformed JSON): Intent={classification['intent']}, Confidence={classification['confidence']}")
        assert classification['intent'] == "unclear"
        assert classification['confidence'] == 0.0

        # Test Case 3: Low Confidence (Confidentiality Threshold)
        mock_completion.return_value.choices = [MagicMock(message=MagicMock(content=json.dumps({"intent": "data", "confidence": 0.4})))]
        classification = router.classify_intent("maybe data?")
        response = router.route_and_respond("maybe data?", classification)
        print(f"Low Confidence Case: Intent={classification['intent']}, Response Preview='{response[:20]}'")
        assert "not exactly sure" in response.lower()

    print("\nAll mock tests passed!")

if __name__ == "__main__":
    test_mock_routing()
