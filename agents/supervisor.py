"""The boss agent
Controls all other agents
Decides which agent will do what
Manages the workflow
Final output comes from this agent"""

from agents.reader_agent import ReaderAgent
from agents.analyzer_agent import AnalyzerAgent
from agents.decision_agent import DecisionAgent

class SupervisorAgent:
    def __init__(self):
        print("Supervisor Agent initialized.")
        self.reader = ReaderAgent()
        self.analyzer = AnalyzerAgent()
        self.decision = DecisionAgent()

    def run(self, text):
        extracted = self.reader.process(text)
        analysis = self.analyzer.process(extracted)
        decision = self.decision.process(analysis)

        return {
            "status": "ok",
            "extracted": extracted,
            "analysis": analysis,
            "decision": decision
        }
