from typing import cast
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_ollama import ChatOllama
from tools import search_research_papers, search_field_experts, fetch_paper_details
from models import ScientiaMateReport

load_dotenv()

SYSTEM_PROMPT = """You are ScientiaMate, an expert academic research assistant.

Your job is to research a topic thoroughly using your tools and then
produce a complete, structured research report. Your main language is English
and will make sure that all accessed research papers are in that same language.

Follow this exact workflow:
1. Call search_research_papers with the user's topic.
2. Call search_field_experts with the same topic.
3. If any paper snippet is too short to extract a meaningful takeaway,
   call fetch_paper_details on that paper's URL.
4. Once you have enough information, compile the ScientiaMateReport.

Be factual, concise, and academically rigorous at all times."""

llm = ChatOllama(model="qwen2.5:14b", temperature=0)
tools = [search_research_papers, search_field_experts, fetch_paper_details]

agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt=SYSTEM_PROMPT,
)

def run_scientiamte(topic: str) -> ScientiaMateReport:
    print(f"\nScientiaMate starting research on: '{topic}'\n")

    result = agent.invoke({"messages": [{"role": "user", "content": topic}]})
    raw_context = result["messages"][-1].content

    structured_llm = llm.with_structured_output(ScientiaMateReport)
    report = cast(ScientiaMateReport, structured_llm.invoke(
        f"Based on this research context, produce the ScientiaMateReport"
        f"for the topic '{topic}'.\nContext:\n{raw_context}"
    ))

    return report
