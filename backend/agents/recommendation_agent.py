from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
import json

load_dotenv()

llm = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY"),
    model="llama-3.3-70b-versatile"
)

def run_recommendation_agent(query: str, news_summary: str, risk_data: dict) -> dict:
    prompt = f"""You are a supply chain risk mitigation expert.

Query: '{query}'
Risk Severity: {risk_data.get('severity')}
Risk Score: {risk_data.get('score')}
Key Risks: {', '.join(risk_data.get('key_risks', []))}
Affected Areas: {', '.join(risk_data.get('affected_areas', []))}

News Context:
{news_summary}

Respond ONLY with a valid JSON object, no markdown, no backticks, no explanation:
{{
  "immediate_actions": ["action1", "action2", "action3"],
  "long_term_strategies": ["strategy1", "strategy2", "strategy3"],
  "alternative_suppliers": ["suggestion1", "suggestion2"],
  "monitoring_signals": ["signal1", "signal2", "signal3"],
  "executive_summary": "2-3 sentence summary of situation and recommended response"
}}"""

    response = llm.invoke(prompt)

    raw = response.content.strip()
    raw = raw.replace("```json", "").replace("```", "").strip()

    try:
        result = json.loads(raw)
    except json.JSONDecodeError:
        result = {
            "immediate_actions": ["Monitor situation closely"],
            "long_term_strategies": ["Diversify supplier base"],
            "alternative_suppliers": ["Evaluate regional alternatives"],
            "monitoring_signals": ["Track news daily"],
            "executive_summary": "Risk assessment completed. Manual review recommended."
        }

    return result