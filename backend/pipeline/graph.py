from agents.news_agent import run_news_agent
from agents.risk_agent import run_risk_agent
from agents.recommendation_agent import run_recommendation_agent
import asyncio

async def run_pipeline(query: str):
    # Step 1: News Agent
    yield {
        "agent": "news",
        "status": "running",
        "message": f"Searching live web for supply chain signals related to '{query}'..."
    }
    await asyncio.sleep(0)

    news_result = await asyncio.to_thread(run_news_agent, query)

    yield {
        "agent": "news",
        "status": "done",
        "message": f"Found {len(news_result['articles'])} articles",
        "articles": news_result["articles"],
        "summary": news_result["summary"]
    }

    # Step 2: Risk Agent
    yield {
        "agent": "risk",
        "status": "running",
        "message": "Scoring risk severity from extracted signals..."
    }
    await asyncio.sleep(0)

    risk_result = await asyncio.to_thread(run_risk_agent, query, news_result["summary"])

    yield {
        "agent": "risk",
        "status": "done",
        "message": f"Risk assessed: {risk_result.get('severity')} ({risk_result.get('score')})",
        "risk": risk_result
    }

    # Step 3: Recommendation Agent
    yield {
        "agent": "recommendation",
        "status": "running",
        "message": "Generating mitigation strategies and action plan..."
    }
    await asyncio.sleep(0)

    rec_result = await asyncio.to_thread(
        run_recommendation_agent, query, news_result["summary"], risk_result
    )

    yield {
        "agent": "recommendation",
        "status": "done",
        "message": "Action plan ready",
        "recommendations": rec_result
    }

    # Final
    yield {
        "agent": "pipeline",
        "status": "complete",
        "message": "Analysis complete"
    }