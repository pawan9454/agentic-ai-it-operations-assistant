# Agentic AI – IT Operations Assistant

## Project Overview
A beginner-friendly Agentic AI project built using OpenAI, LangChain, LangGraph, and LangSmith.

The objective is to create an AI-powered IT Operations Assistant that can investigate Linux server issues using Python tools.

## Technologies
- Python
- OpenAI LLM
- LangChain
- LangGraph
- LangSmith

## Project Structure

```text
Day-1/
├── source/
│   ├── config.py
│   ├── tools.py
│   ├── agent.py
│   └── test_langsmith.py
├── main.py
├── requirements.txt
├── .env
└── .gitignore
```

## Features
- OpenAI LLM integration
- Python tools for server health checks
- Troubleshooting runbook search
- LangGraph agent workflow
- Conversation memory
- LangSmith tracing

## Setup Instructions

1. Clone this repository.
2. Create a Python virtual environment.
3. Install dependencies using `pip install -r requirements.txt`.
4. Configure OpenAI and LangSmith API keys in `.env`.
5. Run `python main.py`.

## Learning Roadmap

- Day 1: OpenAI, LangChain, LangGraph and LangSmith fundamentals.
- Day 2: Memory, RAG, vector databases and advanced agent workflows.

## Disclaimer
Server metrics are simulated for learning purposes. No real infrastructure is modified.