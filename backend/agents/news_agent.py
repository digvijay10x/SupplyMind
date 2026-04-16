from langchain_groq import ChatGroq
from langchain_tavily import TavilySearch
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY"),
    model="llama-3.3-70b-versatile"
)

search_tool = TavilySearch(
    api_key=os.getenv("TAVILY_API_KEY"),
    max_results=6
)

def run_news_agent(query: str) -> dict:
    search_query = f"supply chain disruption risk news {query} 2025"
    response = search_tool.invoke({"query": search_query})

    raw_results = response.get("results", []) if isinstance(response, dict) else []

    articles = []
    for r in raw_results:
        if isinstance(r, dict):
            articles.append({
                "title": r.get("title", "No title"),
                "url": r.get("url", ""),
                "content": r.get("content", "")[:500]
            })

    combined = "\n\n".join([f"Title: {a['title']}\nContent: {a['content']}" for a in articles])

    llm_response = llm.invoke(
        f"You are a supply chain news analyst. Given these news articles about '{query}', "
        f"extract the key supply chain signals, disruptions, and risk indicators. "
        f"Be concise and factual.\n\nArticles:\n{combined}"
    )

    return {
        "articles": articles,
        "summary": llm_response.content
    }