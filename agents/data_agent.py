import yfinance as yf

# Absolute imports — correct for package execution
from smart_portfolio_agent.tools.tech_indicators import compute_indicators
from smart_portfolio_agent.tools.chart_generator import generate_price_chart



class DataAgent:
    def run(self, ticker: str):
        stock = yf.Ticker(ticker)
        hist = stock.history(period="5y")

        indicators = compute_indicators(hist)
        chart_path = generate_price_chart(hist, ticker)

        return {
            "ticker": ticker,
            "history": hist.tail(30).to_dict(),
            "indicators": indicators,
            "chart_path": chart_path,
            "info": stock.info
        }
