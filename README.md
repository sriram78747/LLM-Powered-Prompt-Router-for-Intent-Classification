# LLM Powered Prompt Router

This service intelligently routes user requests to specialized AI personas using a two-step "Classify, then Respond" pattern. It uses a lightweight LLM call to detect intent and then delegates to a specialized "expert" persona for the final response.

## Features
- **Intent Classification**: Detects user intent from a predefined set of labels (code, data, writing, career).
- **Specialized Personas**: Uses distinct system prompts for each expert to ensure high-quality, context-aware responses.
- **Graceful Error Handling**: Defaults to an "unclear" intent if the LLM response is malformed or confidence is low, prompting a clarifying question.
- **Logging**: Records every routing decision and response in a JSON Lines (`.jsonl`) file for observability.
- **Containerized**: Fully containerized using Docker and Docker Compose.

## Project Structure
- `src/router.py`: Core routing logic.
- `src/prompts.py`: Expert persona definitions and classifier prompt.
- `src/llm_client.py`: LiteLLM-based API wrapper.
- `src/logger.py`: JSONL logging utility.
- `main.py`: Entry point and test orchestrator.

## Setup Instructions

### Prerequisites
- Docker and Docker Compose
- API Key (OpenAI or Google Gemini)

### Running Locally (without Docker)
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Create a `.env` file based on `.env.example` and add your API key.
3. Run the application:
   ```bash
   python main.py
   ```

### Running with Docker
1. Create a `.env` file with your API key.
2. Build and run the container:
   ```bash
   docker-compose up --build
   ```

## Test Cases
The application includes a suite of test cases covering diversos user inputs, from clear requests to ambiguous ones. The results are logged to `route_log.jsonl`.

## Design Decisions
- **Classification vs. Monolith**: By separating classification from response generation, we can use cheaper models for the first step and more capable/expensive ones for the second, or simply keep the second step focused for better accuracy.
- **LiteLLM**: Used for its flexibility in switching between different LLM providers (OpenAI, Anthropic, Google, etc.) without changing the code.
- **JSON Mode**: Forced JSON output for classification to ensure reliability.
