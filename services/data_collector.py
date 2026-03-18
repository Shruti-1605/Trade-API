import os
from dotenv import load_dotenv
from tavily import TavilyClient

load_dotenv()
tavily_api_key = os.getenv("TAVILY_API_KEY")

async def get_market_data(sector: str):
    if not tavily_api_key:
        return "Tavily API key missing. Please check .env file."

    client = TavilyClient(api_key=tavily_api_key)
    query = f"Latest {sector} market trends, growth opportunities and news in India 2024-2025"

    try:
        # Advanced search for better AI analysis data
        response = client.search(
            query=query,
            search_depth="advanced",
            max_results=5,
            include_answer=True
        )

        results = []
        for result in response.get('results', []):
            title = result.get('title', 'No Title')
            content = result.get('content', '')
            results.append(f"Title: {title}\nSummary: {content}\n")

        if results:
            return "\n".join(results)
        
        return "No specific news found. Using general segment data."

    except Exception as e:
        import logging
        logging.getLogger("TradeAPI").error(f"Tavily search error: {str(e)}")
        return f"Error gathering real-time data for {sector}: {str(e)}"