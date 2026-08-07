import re
from typing import Dict


def _slugify_project_name(prompt: str) -> str:
    text = prompt.lower()
    text = re.sub(r"[^a-z0-9]+", " ", text)
    text = re.sub(r"\b(build|create|develop|make|design|generate|an|a|the|using|with|for|and|to|app|application|project|platform|website|web|site|using|based)\b", " ", text)
    text = text.strip()

    tech_words = {
        "react",
        "fastapi",
        "postgres",
        "postgresql",
        "jwt",
        "docker",
        "mongodb",
        "tailwind",
        "typescript",
        "monaco",
        "openai",
        "gemini",
        "langgraph",
        "redis",
        "sql",
        "nosql",
        "python",
        "javascript",
    }
    tokens = [token for token in text.split() if token not in tech_words and len(token) > 2]

    if not tokens:
        return "generated-project"

    preferred = ["expense", "tracker", "resume", "analyzer", "assistant", "dashboard", "portfolio", "chatbot", "scheduler", "planner", "manager", "analytics", "classifier", "matcher"]
    filtered = [token for token in tokens if token not in {"authentication", "auth"}]
    if filtered:
        tokens = filtered

    if "ai" in prompt.lower() and "ai" not in tokens:
        tokens = ["ai", *tokens]

    if tokens and tokens[0] == "ai" and len(tokens) > 1:
        tokens = tokens[1:]

    if tokens and tokens[0] in preferred:
        if len(tokens) > 1:
            return "ai-" + "-".join(tokens[:2]) if "ai" in prompt.lower() else "-".join(tokens[:2])
        return tokens[0]

    if "ai" in prompt.lower() and len(tokens) >= 2:
        return "ai-" + "-".join(tokens[:2])

    return "-".join(tokens[:3])


def generate_project_scaffold(prompt: str) -> Dict[str, object]:
    project_name = _slugify_project_name(prompt)

    tech_stack = []
    lower_prompt = prompt.lower()
    if "react" in lower_prompt:
        tech_stack.append("React")
    if "fastapi" in lower_prompt:
        tech_stack.append("FastAPI")
    if "postgres" in lower_prompt or "postgresql" in lower_prompt:
        tech_stack.append("PostgreSQL")
    if "jwt" in lower_prompt or "authentication" in lower_prompt:
        tech_stack.append("JWT")
    if "docker" in lower_prompt:
        tech_stack.append("Docker")

    if not tech_stack:
        tech_stack = ["React", "FastAPI", "PostgreSQL"]

    return {
        "project_name": project_name,
        "requirements": [
            "User authentication",
            "Dashboard and analytics",
            "CRUD operations",
            "Deployment ready configuration",
        ],
        "architecture": {
            "summary": "Client application communicates with a FastAPI backend, which uses PostgreSQL and optional AI services.",
            "layers": ["Frontend", "API", "Database", "Infra"],
        },
        "folder_structure": [
            "frontend/src",
            "backend/app",
            "tests",
            "docs",
            "docker-compose.yml",
            "README.md",
        ],
        "starter_files": {
            "frontend": ["src/main.tsx", "src/App.tsx"],
            "backend": ["app/main.py", "app/routes.py"],
        },
        "database_schema": {
            "users": ["id", "email", "password_hash"],
            "expenses": ["id", "user_id", "amount", "category", "description"],
        },
        "api_endpoints": [
            {"method": "POST", "path": "/auth/login", "purpose": "Authenticate user"},
            {"method": "POST", "path": "/expenses", "purpose": "Create expense"},
            {"method": "GET", "path": "/expenses", "purpose": "List expenses"},
        ],
        "readme": f"# {project_name}\n\nStarter project generated from your idea.",
        "roadmap": [
            "Week 1: Setup authentication and database",
            "Week 2: Build dashboard and CRUD APIs",
            "Week 3: Add deployment and tests",
        ],
        "docker_config": {
            "compose": "version: '3.9'",
            "services": ["backend", "db"],
        },
        "tech_stack": tech_stack,
    }
