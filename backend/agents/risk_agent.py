from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
import json

load_dotenv()

llm = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY"),
    model="llama-3.3-70b-versatile"
)

def run_risk_agent(query: str, news_summary: str) -> dict:
    prompt = f"""You are a supply chain risk scoring expert.

Based on this news summary about '{query}', assess the supply chain risk.

News Summary:
{news_summary}

Respond ONLY with a valid JSON object, no markdown, no backticks, no explanation:
{{
  "severity": "LOW" or "MEDIUM" or "HIGH" or "CRITICAL",
  "score": a float between 0.0 and 1.0,
  "key_risks": ["risk1", "risk2", "risk3"],
  "affected_areas": ["area1", "area2"],
  "confidence": a float between 0.0 and 1.0
}}"""

    response = llm.invoke(prompt)
    
    raw = response.content.strip()
    raw = raw.replace("```json", "").replace("```", "").strip()
    
    try:
        result = json.loads(raw)
    except json.JSONDecodeError:
        result = {
            "severity": "MEDIUM",
            "score": 0.5,
            "key_risks": ["Unable to parse risks"],
            "affected_areas": ["Unknown"],
            "confidence": 0.3
        }
    
    return result