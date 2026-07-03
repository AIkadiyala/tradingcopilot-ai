import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


def explain_setup(setup: dict) -> str:
    api_key = os.getenv("OPENAI_API_KEY")
    model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    fallback = _fallback_explanation(setup)
    if not api_key:
        return fallback + "\n\nAdd OPENAI_API_KEY to .env to enable ChatGPT explanation."
    try:
        client = OpenAI(api_key=api_key)
        prompt = f"""
Explain this trade setup like a trading coach. Keep it clear and practical.
Do not promise profits. Mention invalidation and risk management.
Setup: {setup}
"""
        resp = client.chat.completions.create(
            model=model,
            messages=[{"role":"system","content":"You are a cautious trading coach. Educational only."}, {"role":"user","content":prompt}],
            temperature=0.2,
        )
        return resp.choices[0].message.content
    except Exception as e:
        return fallback + f"\n\nOpenAI explanation failed: {e}"


def _fallback_explanation(setup):
    reasons = "\n".join([f"- {r}" for r in setup.get("reasons", [])])
    return f"""{setup['ticker']} setup: {setup['bias']} with confidence score {setup['confidence_score']}/100.

Entry: {setup['entry']}
Stop: {setup['stop']}
Target 1: {setup['target_1']}
Risk/Reward: {setup['risk_reward']}

Why:\n{reasons}

Invalidation: the setup weakens if price loses support or market conditions turn risk-off."""
