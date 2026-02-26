from crewai import Task
from agents import *

DocumentParsingTask = Task(
    description="Parse financial documents and structure raw text",
    expected_output="Structured document sections",
    agent=DocumentParserAgent
)

FinancialMetricsTask = Task(
    description="Extract financial metrics and KPIs",
    expected_output="Structured financial metrics",
    agent=FinancialDataAgent
)

RiskAnalysisTask = Task(
    description="Identify risks and weaknesses",
    expected_output="Risk report",
    agent=RiskAnalysisAgent
)

SummaryTask = Task(
    description="Generate financial summary",
    expected_output="Readable summary",
    agent=SummaryAgent
)

InsightTask = Task(
    description="Generate strategic insights",
    expected_output="Business recommendations",
    agent=InsightAgent
)