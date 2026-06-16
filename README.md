# Task B12: Assessment Report Generator

## 🎯 Objective
The goal of this task is to automatically generate assessment summaries for candidates. The system calculates an overall score, provides a performance summary, and makes a recommendation based on the assessment results.

## 🛠️ Features
- **Automatic Scoring:** Calculates the average score from multiple domains.
- **Performance Summary:** Generates a descriptive summary based on the overall score.
- **Automated Recommendation:** Determines whether a candidate should "Proceed" or requires a "Review".
- **Edge Case Handling:** Gracefully handles incomplete assessments or missing score data.

## ⚙️ Constraints & Edge Cases
- **Incomplete Assessments:** If the assessment status is not "completed", the generator provides an error message and recommends completion before proceeding.
- **Missing Data:** Handles cases where score objects are empty.

## 📂 File Structure
- `report_generator.py`: Contains the core `generate_assessment_report` logic.
- `example_usage.py`: Demonstration script showing various test cases.
- `README.md`: This documentation.

## 🚀 How to Run
To see the generator in action, run the following command in your terminal:

```bash
python example_usage.py
```

## ✅ Deliverables
- [x] Automated report generation logic.
- [x] Handling of incomplete assessments.
- [x] Documentation and demonstration script.

## 📄 Sample Output (JSON)
```json
{
  "overall_score": 82,
  "performance_summary": "Excellent performance, demonstrating strong domain knowledge.",
  "recommendation": "Proceed"
}
```
