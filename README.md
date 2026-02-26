# Financial Document Analyzer (CrewAI)

## Overview
This project is a multi-agent AI system built using CrewAI for analyzing financial documents.  
It automates document parsing, financial metric extraction, risk analysis, summarization, and strategic insight generation using AI agents.

This project was developed as part of an AI Internship Debug Challenge to fix bugs, improve prompt efficiency, and optimize agent workflows.

---

## Architecture
Multi-Agent Pipeline:

Document Parser Agent  
→ Financial Metrics Agent  
→ Risk Analysis Agent  
→ Summary Agent  
→ Strategic Insight Agent  

Each agent performs a specialized task and passes structured output to the next agent in the pipeline.

---

## Agents
- Document Parser Agent – Extracts structured text from documents  
- Financial Data Agent – Extracts KPIs and financial metrics  
- Risk Analysis Agent – Identifies financial and operational risks  
- Summary Agent – Generates human-readable summaries  
- Insight Agent – Produces strategic business insights and recommendations  

---

## Bugs Found and Fixed
- Incorrect LLM provider configuration  
- Broken agent-task bindings  
- Invalid workflow orchestration  
- Missing task chaining  
- Schema mismatches  
- Inefficient prompt design  
- No structured data flow  
- Improper agent configuration  
- Duplicate unused agents  
- Incorrect model naming  

---

## Setup Instructions


## Recruiter Summary

This project is a production-style multi-agent AI system built using CrewAI for financial document analysis.  
It demonstrates agent orchestration, AI workflow design, and automated decision intelligence generation.

The system uses specialized AI agents to perform:
- Financial document parsing  
- KPI and metric extraction  
- Risk and uncertainty analysis  
- Automated summarization  
- Strategic business insight generation  

This project showcases practical skills in:
- Multi-agent AI architecture  
- Prompt engineering  
- AI workflow orchestration  
- System design  
- Debugging and optimization  
- Scalable AI system engineering  

It was developed as part of an AI Internship Debug Challenge involving debugging, optimization, and architectural improvements in an AI-based financial analysis system.

```bash
pip install -r requirements.txt
python main.py
