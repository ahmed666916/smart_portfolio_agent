from smart_portfolio_agent.tools.google_search_tool import google_search


class NewsAgent:
    def run(self, ticker: str):
        query = f"{ticker} stock latest news"
        results = google_search(query)

        cleaned = []
        for item in results:
            cleaned.append({
                "title": item.get("title", ""),
                "snippet": item.get("snippet", ""),
                "link": item.get("link", ""),
            })

        return cleaned
