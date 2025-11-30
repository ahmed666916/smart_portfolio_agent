from vertexai.preview import reasoning_engines

from smart_portfolio_agent.agents.data_agent import DataAgent
from smart_portfolio_agent.agents.news_agent import NewsAgent
from smart_portfolio_agent.agents.sentiment_agent import SentimentAgent
from smart_portfolio_agent.agents.report_agent import ReportAgent

from smart_portfolio_agent.memory.session_service import SessionService
from smart_portfolio_agent.memory.memory_bank import MemoryBank


class SupervisorAgent:
    def __init__(self):
        self.data_agent = DataAgent()
        self.news_agent = NewsAgent()
        self.sentiment_agent = SentimentAgent()
        self.report_agent = ReportAgent()
        self.sessions = SessionService()
        self.memory_bank = MemoryBank()

    def run_analysis(self, ticker: str, session_id: str = None):
        session_id = self.sessions.create_or_load_session(session_id)

        data = self.data_agent.run(ticker)
        news = self.news_agent.run(ticker)
        sentiment = self.sentiment_agent.run(news)

        compacted_context = {
            "ticker": ticker,
            "data": data,
            "news": news,
            "sentiment": sentiment
        }

        report = self.report_agent.generate_report(compacted_context)

        self.memory_bank.save(ticker, report)

        return {
            "session_id": session_id,
            "report": report
        }
