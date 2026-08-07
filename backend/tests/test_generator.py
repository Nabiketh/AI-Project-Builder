import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from generator import generate_project_scaffold


def test_generates_project_scaffold_with_expected_sections():
    result = generate_project_scaffold(
        "Build an AI expense tracker using React, FastAPI, PostgreSQL, JWT authentication, and Docker."
    )

    assert result["project_name"] == "ai-expense-tracker"
    assert "requirements" in result
    assert "architecture" in result
    assert "folder_structure" in result
    assert "starter_files" in result
    assert "database_schema" in result
    assert "api_endpoints" in result
    assert "readme" in result
    assert "roadmap" in result
    assert "docker_config" in result
    assert any("fastapi" in tech.lower() for tech in result["tech_stack"])
