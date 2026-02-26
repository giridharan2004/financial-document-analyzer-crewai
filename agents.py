from crewai import Agent
from config import llm

DocumentParserAgent = Agent(
    role="Financial Document Parser",
    goal="Extract structured text from financial documents",
    backstory="Expert in document processing and text structuring",
    llm=llm
)

FinancialDataAgent = Agent(
    role="Financial Data Analyst",
    goal="Extract KPIs and financial metrics",
    backstory="Expert in financial data analysis",
    llm=llm
)

RiskAnalysisAgent = Agent(
    role="Financial Risk Analyst",
    goal="Identify risks and weaknesses",
    backstory="Expert in financial risk assessment",
    llm=llm
)

SummaryAgent = Agent(
    role="Financial Summary Generator",
    goal="Generate summaries",
    backstory="Expert in summarization",
    llm=llm
)

InsightAgent = Agent(
    role="Strategic Insight Generator",
    goal="Generate business insights",
    backstory="Business strategist AI",
    llm=llm
)