"""Reporting module for exporting learner statistics."""
import csv
import io

def generate_learner_csv(learners: list[dict]) -> str:
    """Generate a CSV string from learner records."""
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=["id", "name", "hub", "tier"])
    writer.writeheader()
    for learner in learners:
        writer.writerow(learner)
    return output.getvalue()
