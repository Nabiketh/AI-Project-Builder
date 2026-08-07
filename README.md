# AI Project Builder

AI Project Builder is a lightweight MVP that turns a plain-English project idea into a structured starter scaffold. Users can describe an application in natural language, and the system returns a practical blueprint with requirements, architecture, folder structure, starter files, API endpoints, database schema, roadmap, Docker configuration, and a basic README.

## Project Overview

This project demonstrates an agent-style workflow for software creation:

1. The user provides a prompt describing the app they want to build.
2. The backend analyzes the prompt and infers a relevant tech stack.
3. The generator produces a starter project structure and documentation.
4. The result can be reviewed in a simple web UI or consumed through the API.

## Key Features

- Natural-language project prompt input
- Tech stack detection from the prompt
- Basic scaffold generation for:
  - requirements
  - architecture overview
  - folder structure
  - starter files
  - database schema
  - API endpoints
  - README content
  - development roadmap
  - Docker config
- FastAPI backend with a simple REST endpoint
- Lightweight frontend for interactive testing
- Basic regression test coverage for the generator

## Tech Stack

- Python
- FastAPI
- Pydantic
- Uvicorn
- pytest
- HTML/CSS/JavaScript

## Project Structure

```text
AI-Project-Builder/
├── backend/
│   ├── generator.py
│   ├── main.py
│   └── tests/
│       └── test_generator.py
├── frontend/
│   └── index.html
├── README.md
└── requirements.txt
```

## Installation

1. Create and activate a virtual environment if needed.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Application

### Start the backend

```bash
uvicorn backend.main:app --reload
```

Then open:

```text
http://127.0.0.1:8000/
```

### API usage

Send a POST request to the generation endpoint:

```bash
curl -X POST http://127.0.0.1:8000/generate \
  -H "Content-Type: application/json" \
  -d '{"prompt":"Build an AI expense tracker using React, FastAPI, PostgreSQL, JWT authentication, and Docker."}'
```

The response will include a JSON object with:

- project_name
- requirements
- architecture
- folder_structure
- starter_files
- database_schema
- api_endpoints
- readme
- roadmap
- docker_config
- tech_stack

## Example Prompt

```text
Build an AI expense tracker using React, FastAPI, PostgreSQL, JWT authentication, and Docker.
```

## Testing

Run the regression test with:

```bash
pytest backend/tests/test_generator.py
```

## Future Enhancements

This MVP is intentionally simple, but it can be expanded into a much more powerful platform by adding:

- real AI model integration with OpenAI or Gemini
- multi-agent orchestration for planning, coding, testing, and documentation
- project export as ZIP or GitHub repository
- React/TypeScript frontend with richer UI components
- database and deployment generation for production environments
- persistent project history and saved generations

## Why This Project Matters

This project is useful for demonstrating how AI can move beyond chat and into structured software generation. It shows how a prompt can be turned into a practical starter architecture, which is a strong foundation for building more advanced agentic development tools.
