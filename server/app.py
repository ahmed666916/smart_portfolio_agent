import sys
import os

# Ensure root package path is available
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from flask import Flask, request, jsonify
from smart_portfolio_agent.agents.supervisor_agent import SupervisorAgent   # <-- FIXED IMPORT

app = Flask(__name__)
agent = SupervisorAgent()

@app.post("/analyze")
def analyze():
    data = request.json or {}
    ticker = data.get("ticker", "AAPL")
    session_id = data.get("session_id")

    result = agent.run_analysis(ticker, session_id)
    return jsonify(result)

@app.get("/")
def home():
    return "Smart Portfolio Agent Running"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
