from crewai import Crew
from agents import *
from tasks import *

crew = Crew(
    agents=[
        DocumentParserAgent,
        FinancialDataAgent,
        RiskAnalysisAgent,
        SummaryAgent,
        InsightAgent
    ],
    tasks=[
        DocumentParsingTask,
        FinancialMetricsTask,
        RiskAnalysisTask,
        SummaryTask,
        InsightTask
    ],
    process="sequential"
)