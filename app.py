'''
This is the main file
Runs the whole system
Calls supervisor agent
Later we will add FastAPI here for a UI
'''

from agents.supervisor import SupervisorAgent

supervisor = SupervisorAgent()

if __name__ == "__main__":
    result = supervisor.run("This is a great example. The system is working good.")
    print(result)
