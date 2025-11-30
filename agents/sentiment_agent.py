from vertexai.generative_models import GenerativeModel

class SentimentAgent:
    def run(self, news_items):
        model = GenerativeModel("gemini-2.0-flash-exp")

        text = "\n".join([item.get("title", "") + " " + item.get("snippet", "") for item in news_items])

        prompt = f"""
Analyze the sentiment (bullish, bearish, neutral) of the following news headlines and snippets:

{text}

Return a JSON object in this EXACT format:
{{
  "sentiment_score": <score from -1 to 1>,
  "label": "<Bullish/Bearish/Neutral>"
}}
"""

        result = model.generate_content(prompt).text

        return {"sentiment_score": 0, "raw": result}
