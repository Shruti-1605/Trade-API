import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Groq API key missing")

client = Groq(api_key=api_key)

def analyze_data(sector: str, data: str):
    try:
        # Upgraded India-Specific Professional Prompt
        prompt = f"""
        Role: Senior Equity Research Analyst (Indian Markets)
        Task: Provide a high-impact, specific analysis of the '{sector.upper()}' sector in India.
        
        CONTEXT & NEWS DATA:
        {data}

        INSTRUCTIONS:
        - Provide the response in valid JSON format.
        - Focus heavily on India-specific context and real trends.
        - Mention key segments like IT Services, SaaS, Fintech, or domestic manufacturing where relevant.
        - The 'overview' should be detailed, mentioning growth pace and digital adoption.
        - The 'conclusion' must be smart and professional (outlook + investment duration + risk level).
        - Use simple but professional English.

        JSON STRUCTURE EXAMPLE:
        {{
            "overview": "India's {sector} sector is growing at 12-15% CAGR, especially in segments like [Segment Name], driven by rising digital adoption.",
            "opportunities": [
                "Specific trend or government initiative (e.g. PLI scheme)",
                "Growth in specific sub-segment",
                "Increasing institutional investment"
            ],
            "risks": [
                "Specific risk like global headwind or local regulation",
                "Internal sector challenge"
            ],
            "conclusion": "Overall positive outlook. Suitable for long-term investment with moderate risk."
        }}
        """

        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are a professional financial analyst. Always respond in valid JSON format."},
                {"role": "user", "content": prompt}
            ],
            response_format={ "type": "json_object" }
        )

        import json
        structured_data = json.loads(completion.choices[0].message.content)
        return structured_data, "success"

    except Exception as e:
        import logging
        logging.getLogger("TradeAPI").error(f"Groq generation error: {str(e)}")
        # Fallback report if AI fails
        fallback_report = f"""
# {sector.capitalize()} Market Analysis (Fallback)

**Note: High demand detected. Providing a summary based on raw market headlines.**

## Summary of Market Data
{str(data)[:1000]}...

## Key Sector Highlights
- Sector: {sector.capitalize()}
- Region: India
- Status: Fallback analysis generated due to service unavailability.

Please try again in a few minutes for a detailed AI-powered analysis.
"""
        return fallback_report, "fallback used due to quota limit"