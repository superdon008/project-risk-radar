from dotenv import load_dotenv
from src.analyzer import load_project_artifacts, analyze_project_risks

load_dotenv()

# Ground truth planted in sample_data/
EXPECTED_RISKS = [
    {"ticket": "PROJ-102", "category": "Silent Blocker"},
    {"ticket": "PROJ-105", "category": "Scope Creep"},
]

def run_eval():
    context = load_project_artifacts("sample_data")
    result = analyze_project_risks(context)

    detected_pairs = [
        (ticket, risk.category)
        for risk in result.risks
        for ticket in risk.affected_tickets
    ]

    hits = 0
    for expected in EXPECTED_RISKS:
        pair = (expected["ticket"], expected["category"])
        if pair in detected_pairs:
            hits += 1
            print(f"[PASS] Caught planted risk: {pair}")
        else:
            print(f"[FAIL] Missed planted risk: {pair}")

    recall = (hits / len(EXPECTED_RISKS)) * 100
    print(f"\nRecall Score: {recall:.0f}% ({hits}/{len(EXPECTED_RISKS)} expected risks found)")
    print(f"Total Risks Flagged: {len(result.risks)}")

if __name__ == "__main__":
    run_eval()


