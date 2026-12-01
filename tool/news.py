from langchain_tavily import TavilySearch
from langchain.tools import tool

tavily_client = TavilySearch(max_results = 3,topic="news",time_range = "day")

@tool 
def get_news(city: str) -> str: 
    """Get latest news about the city"""
    response = tavily_client.invoke(input = f"Latest {city} news",)
    results = response.get("results",[])
    
    if not results: 
        return f"No news found for {city}"
    
    news_list = [] 

    for r in results: 
        title = r.get("title", "No title")
        url = r.get("url","")
        snippet = r.get("content", "")

        news_list.append(
            f"-{title}\n {url}\n {snippet[:100]}..."
        )
    return f"Latest news in {city}: \n\n" + "\n\n".join(news_list)