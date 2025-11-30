from vertexai.generative_models import GenerativeModel


class ReportAgent:
    def generate_report(self, ctx):
        # Load Gemini model
        model = GenerativeModel("gemini-2.0-pro-exp")

        # ---------- Clean Indicators ----------
        indicators = ctx["data"].get("indicators", {})
        sma50 = indicators.get("SMA50", "N/A")
        sma200 = indicators.get("SMA200", "N/A")
        rsi = indicators.get("RSI", "N/A")

        # ---------- Clean News ----------
        news_items = ctx.get("news", [])
        if not news_items:
            news_summary = "No significant recent news found."
        else:
            lines = []
            for n in news_items:
                if isinstance(n, dict):
                    title = n.get("title", "")
                    snippet = n.get("snippet", "")
                    lines.append(f"- {title}: {snippet}")
            news_summary = "\n".join(lines) if lines else "No readable news available."

        # ---------- Clean Sentiment ----------
        sentiment_score = ctx.get("sentiment", {}).get("sentiment_score", 0.0)
        sentiment_text = (
            "Bullish" if sentiment_score > 0.25 else
            "Bearish" if sentiment_score < -0.25 else
            "Neutral"
        )

        # ---------- LLM Prompt ----------
        prompt = f"""
You are a financial research analyst.

Generate a clean, structured professional investment research summary for the stock **{ctx['ticker']}**.

### Technical Summary
- SMA-50: {sma50}
- SMA-200: {sma200}
- RSI: {rsi}

### Recent News
{news_summary}

### Sentiment Analysis
- Sentiment Score: {sentiment_score}
- Interpretation: {sentiment_text}

### REQUIRED SECTIONS
Please produce the following sections clearly separated:

1. **Summary**
2. **Trend Analysis** (use indicators to determine bullish/bearish trend)
3. **Financial Overview** (use general financial reasoning)
4. **AI/Tech Impact** (only if relevant)
5. **Risks**
6. **Final Take / Investment Thesis**

Write in a concise, professional tone.
"""

        # ---------- Generate ----------
        response = model.generate_content(prompt)

        # Extract text safely
        if hasattr(response, "text") and response.text:
            return response.text.strip()
        elif hasattr(response, "candidates") and response.candidates:
            return response.candidates[0].content.parts[0].text.strip()

        return "Error: No text returned by Gemini."
