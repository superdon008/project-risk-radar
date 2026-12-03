from pathlib import Path
from dotenv import load_dotenv
from src.analyzer import load_project_artifacts, analyze_project_risks
from src.report_builder import generate_markdown_reports


def main():
    load_dotenv()

    print("1. Ingesting project artifacts...")
    context = load_project_artifacts("sample_data")

    print("2. Analyzing cross-team dependencies and risks...")
    analysis = analyze_project_risks(context)

    print("3. Generating stakeholder reports...")
    exec_report, team_digest = generate_markdown_reports(analysis)

    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)

    (output_dir / "executive_status_report.md").write_text(exec_report, encoding="utf-8")
    (output_dir / "team_action_digest.md").write_text(team_digest, encoding="utf-8")

    print(f"Done! Overall RAG Status: {analysis.overall_rag_status}")
    print("Reports saved to /output")


if __name__ == "__main__":
    main()
