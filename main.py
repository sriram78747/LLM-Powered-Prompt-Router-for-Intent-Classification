import os
import sys
from dotenv import load_dotenv
from src.router import RouterService
from src.logger import RouteLogger

# Load environment variables
load_dotenv()

def main():
    # Check for API key
    if not os.getenv("OPENAI_API_KEY") and not os.getenv("GEMINI_API_KEY"):
        print("Warning: No LLM API key found in environment variables.")
        print("Please set OPENAI_API_KEY or GEMINI_API_KEY in a .env file.")

    router = RouterService()
    logger = RouteLogger()

    test_messages = [
        "how do i sort a list of objects in python?",
        "explain this sql query for me",
        "This paragraph sounds awkward, can you help me fix it?",
        "I'm preparing for a job interview, any tips?",
        "what's the average of these numbers: 12, 45, 23, 67, 34",
        "Help me make this better.",
        "I need to write a function that takes a user id and returns their profile, but also i need help with my resume.",
        "hey",
        "Can you write me a poem about clouds?",
        "Rewrite this sentence to be more professional.",
        "I'm not sure what to do with my career.",
        "what is a pivot table",
        "fxi thsi bug pls: for i in range(10) print(i)",
        "How do I structure a cover letter?",
        "My boss says my writing is too verbose."
    ]

    print("--- Starting Prompt Router Test ---")
    
    for message in test_messages:
        print(f"\nUser: {message}")
        
        # 1. Classify
        classification = router.classify_intent(message)
        intent = classification.get("intent", "unclear")
        confidence = classification.get("confidence", 0.0)
        
        print(f"Detected Intent: {intent} (Confidence: {confidence:.2f})")
        
        # 2. Route and Respond
        response = router.route_and_respond(message, classification)
        print(f"Expert: {response[:150]}..." if len(response) > 150 else f"Expert: {response}")
        
        # 3. Log
        logger.log(intent, confidence, message, response)

    print("\n--- Testing Complete. Logs written to route_log.jsonl ---")

if __name__ == "__main__":
    # If a message is passed as a command line argument, process only that
    if len(sys.argv) > 1:
        load_dotenv()
        router = RouterService()
        logger = RouteLogger()
        message = " ".join(sys.argv[1:])
        classification = router.classify_intent(message)
        response = router.route_and_respond(message, classification)
        logger.log(classification["intent"], classification["confidence"], message, response)
        print(f"\nIntent: {classification['intent']} ({classification['confidence']})")
        print(f"Response: {response}")
    else:
        main()
