import json

def generate_assessment_report(data):
    """
    Generates an assessment summary report based on candidate scores and status.
    
    Args:
        data (dict): Raw assessment data including candidate_id, status, and scores.
        
    Returns:
        dict: A summary report containing overall_score, performance_summary, and recommendation.
    """
    # Handle constraints: Incomplete assessments
    if data.get("status") != "completed" or not data.get("scores"):
        return {
            "error": "Assessment incomplete. Cannot generate full report.",
            "overall_score": None,
            "performance_summary": "Incomplete data provided.",
            "recommendation": "Do not proceed - Completion Required"
        }

    scores = data.get("scores", {})
    
    # Calculate overall score (average)
    if not scores:
        overall_score = 0
    else:
        overall_score = sum(scores.values()) / len(scores)
    
    # Rounding for cleanliness (e.g., 82.0 or 82)
    overall_score = round(overall_score, 2)
    if overall_score.is_integer():
        overall_score = int(overall_score)

    # Determine performance summary and recommendation
    if overall_score >= 80:
        performance_summary = "Excellent performance, demonstrating strong domain knowledge."
        recommendation = "Proceed"
    elif overall_score >= 60:
        performance_summary = "Good overall performance, with some areas for improvement."
        recommendation = "Proceed"
    else:
        performance_summary = "Performance below expectations. Further training or review required."
        recommendation = "Review Required"

    return {
        "overall_score": overall_score,
        "performance_summary": performance_summary,
        "recommendation": recommendation
    }

if __name__ == "__main__":
    # Internal test/example
    sample_data = {
        "candidate_id": "STU-001",
        "status": "completed",
        "scores": {
            "math": 85,
            "science": 90,
            "english": 71
        }
    }
    report = generate_assessment_report(sample_data)
    print(json.dumps(report, indent=2))
