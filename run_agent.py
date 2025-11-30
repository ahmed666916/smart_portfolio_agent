import sys
import os

# ---------------------------------------------------------
# FIX: Make sure Python can find the project root directory
# ---------------------------------------------------------
ROOT_DIR = os.path.abspath(os.path.dirname(__file__))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)
# ---------------------------------------------------------

from agents.supervisor_agent import SupervisorAgent

if __name__ == "__main__":
    agent = SupervisorAgent()
    result = agent.run_analysis("AAPL")

    print("\n===================== FINAL REPORT =====================\n")
    print(result["report"])
    print("\n=========================================================\n")
