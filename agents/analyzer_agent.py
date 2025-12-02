'''
analyzer_agent.py
Understands the extracted information
Adds logic, interpretation
Example: sentiment, risk, category, meaning
'''
class AnalyzerAgent:
    def __init__(self):
        print("Analyzer Agent initialized.")

    def process(self, extracted_data: dict):
        text = extracted_data.get("original_text", "")

        # Simple sentiment rule (just for starting)
        if any(word in text.lower() for word in ["good", "great", "excellent", "happy"]):
            sentiment = "positive"
        elif any(word in text.lower() for word in ["bad", "sad", "poor", "terrible"]):
            sentiment = "negative"
        else:
            sentiment = "neutral"

        length_type = "long" if extracted_data.get("word_count", 0) > 20 else "short"

        return {
            "sentiment": sentiment,
            "length_type": length_type
        }
