'''
decision_agent.py
Makes decisions based on analysis
Example:
“Send email”
“Update database”
“Approve or reject”
“Assign priority”
'''
class DecisionAgent:
    def __init__(self):
        print("Decision Agent initialized.")

    def process(self, analysis: dict):
        sentiment = analysis.get("sentiment")
        length_type = analysis.get("length_type")

        # Simple logic for decisions
        if sentiment == "negative":
            action = "Flag for manual review"
        elif sentiment == "positive" and length_type == "short":
            action = "Auto approve"
        elif sentiment == "positive" and length_type == "long":
            action = "Summarize content"
        else:
            action = "Store for reference"

        return {
            "decision": action
        }

