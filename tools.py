import os
from dotenv import load_dotenv
from langchain.tools import tool
from tavily import TavilyClient
from typing import List

load_dotenv()
client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool
def search_research_papers(query: str) -> List[dict]:
    """
    Searches for the 5 most relevant published research papers on a given topic.
    Returns a list of dicts with title, url, and snippet.
    Use this first when the user provides a research topic.
    """
    results = client.search(
        query=f"{query} research paper",
        max_results=5,
        search_depth="advanced",
        include_domains=[
            "arxiv.org",
            "pubmed.ncbi.nlm.nih.gov",
            "semanticscholar.org",
            "researchgate.net"
        ],
    )
    return [
        {
            "title": r.get("title"),
            "url": r.get("url"),
            "snippet": r.get("content", "")[:500]
        }
        for r in results.get("results", [])
    ]
        
@tool
def search_field_experts(topic: str) -> str:
    """
    Search for the 5 most notable authors, researchers, or personalities
    in a given academic or scientific field.
    Use this after finding research papers to identify key contributors. 
    """
    
    results = client.search(
        query=f"most influential researchers authors {topic} field",
        max_results=5,
        search_depth="advanced",
    )
    # The LLM will extract names from the raw text
    combined = " ".join(
        r.get("content", "")[:400] for r in results.get("results", [])
    )
    return combined

@tool
def fetch_paper_details(url: str) -> str:
    """
    Fetches and returns the detailed text content of a specific research paper
    or academic page by URL. Use this to get deeper information about a
    paper when the snippet is insufficient to form a proper takeaway.
    """
    try:
        result = client.extract(urls=[url])   # Tavily's extract endpoint
        pages = result.get("results", [])
        if pages:
            return pages[0].get("raw_content", "")[:1500]
        return "Could not extract content from this URL."
    except Exception as e:
        return f"Extraction failed: {str(e)}"