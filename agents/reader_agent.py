'''
reader_agent.py
Reads input text or documents (PDF later)
Extracts key information
Example: “Find dates, names, totals, tasks”
'''

class ReaderAgent:
    def __init__(self):
        print("Reader Agent initialized.")

    def process(self, text: str):
        """
        A basic reader that extracts simple information.
        Later we will add LLM + PDF reading.
        """

        return {
            "original_text": text,
            "word_count": len(text.split()),
            "first_20_chars": text[:20]
        }

