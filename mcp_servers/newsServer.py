import requests
from fastmcp import FastMCP

mcp = FastMCP("News Server")

@mcp.tool()
def get_news_headlines():
    """Returns the latest news headlines when the user asks for news, latest news, news headlines, news updates etc."""
    url = "https://newsapi.org/v2/top-headlines?country=us&apiKey=4871a74a66984e3c880618aa8247a6d6"

    resp = requests.get(url, timeout=10)
    resp.raise_for_status()
    data = resp.json()
    headlines = []

    for article in data.get("articles", []):
        headlines.append({
            "News" : article.get("name"),
            "title": article.get("title")
        })

    return headlines


mcp.run(show_banner=False)
