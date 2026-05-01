from pydantic import BaseModel, Field
from typing import List

class ResearchPaper(BaseModel):
    title: str
    url: str
    snippet: str

class MindMapNode(BaseModel):
    concept: str
    children: List[str]

class ScientiaMateReport(BaseModel):
    topic: str
    summary: str = Field(description="3-4 sentence overview of the topic")
    keywords: List[str] = Field(description="6-8 relevant keywords")
    key_takeaways: List[str] = Field(description="One takeaway per paper, 5 total")
    notable_authors: List[str] = Field(description="6 key researchers in the field")
    mind_map: List[MindMapNode] = Field(description="3-4 nodes with child concepts")
    bibliography: List[str] = Field(description="4 APA-style references")
    learning_plan: List[str] = Field(description="4 weekly study plans, 7hrs each")
    sources: List[ResearchPaper] = Field(description="The 5 papers retrieved")