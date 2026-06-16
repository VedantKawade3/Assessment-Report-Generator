import json
from report_generator import generate_assessment_report

def run_demonstration():
    print("--- Assessment Report Generator Demonstration ---\n")

    # Case 1: Complete Assessment
    complete_assessment = {
        "candidate_id": "CAND-101",
        "status": "completed",
        "scores": {
            "Python": 88,
            "NLP": 82,
            "Machine Learning": 75,
            "System Design": 83
        }
    }
    print("Case 1: Generating report for a COMPLETED assessment...")
    report1 = generate_assessment_report(complete_assessment)
    print(json.dumps(report1, indent=2))
    print("-" * 50)

    # Case 2: Incomplete Assessment
    incomplete_assessment = {
        "candidate_id": "CAND-102",
        "status": "incomplete",
        "scores": {
            "Python": 45
        }
    }
    print("\nCase 2: Generating report for an INCOMPLETE assessment...")
    report2 = generate_assessment_report(incomplete_assessment)
    print(json.dumps(report2, indent=2))
    print("-" * 50)

    # Case 3: Missing Scores
    missing_scores_assessment = {
        "candidate_id": "CAND-103",
        "status": "completed",
        "scores": {}
    }
    print("\nCase 3: Generating report for an assessment with MISSING SCORES...")
    report3 = generate_assessment_report(missing_scores_assessment)
    print(json.dumps(report3, indent=2))
    print("-" * 50)

if __name__ == "__main__":
    run_demonstration()
