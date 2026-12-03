import os
from pathlib import Path
from google import genai
from google.genai import types
from src.schemas import ProjectStatusAnalysis


def load_project_artifacts(data_dir: str = "sample_data") -> str:
    """Reads CSV, Markdown, and text logs into a single structured context block."""
    base_path = Path(data_dir)
    artifacts = []

    for file_path in sorted(base_path.iterdir()):
        if file_path.is_file():
            content = file_path.read_text(encoding="utf-8")
            artifacts.append(f"=== SOURCE FILE: {file_path.name} ===\n{content}\n")

    return "\n".join(artifacts)


def analyze_project_risks(context_blob: str) -> ProjectStatusAnalysis:
    """Sends project artifacts to Gemini and returns validated structured risk data."""
    client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

    system_instruction = """
    You are a Senior Technical Program Manager auditing project health.
    Cross-reference the official task tracker (CSV) against informal meeting notes and chat logs.
    
    Look specifically for:
    1. Silent Blockers: Work marked 'In Progress' or 'On Track' in the tracker, but chat/notes reveal a dependency delay.
    2. Scope Creep: New features, edge cases, or requirements agreed upon in chat/meetings that are not in the tracker.
    3. Schedule Slippage: Informal mentions of missed dates or slower velocity that contradict official due dates.

    Do not flag normal engineering discussions as risks unless they impact timeline, scope, or dependencies.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=f"Audit the following project artifacts and identify hidden risks:\n\n{context_blob}",
        config=types.GenerateContentConfig(
            system_instruction=system_instruction,
            response_mime_type="application/json",
            response_schema=ProjectStatusAnalysis,
            temperature=0.1,  # Low temperature for consistent, factual extraction
        ),
    )

    return ProjectStatusAnalysis.model_validate_json(response.text)
