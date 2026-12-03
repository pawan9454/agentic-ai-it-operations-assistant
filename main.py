
from source.agent import agent
import os
from dotenv import load_dotenv

load_dotenv()

print("LangSmith Configuration:")

print(
    "Tracing Enabled:",
    os.getenv("LANGSMITH_TRACING")
)

print(
    "API Key Configured:",
    bool(os.getenv("LANGSMITH_API_KEY"))
)

print(
    "Project Name:",
    os.getenv("LANGSMITH_PROJECT")
)

user_question = """
Investigate high memory usage on linux-server-01
and suggest solutions.
"""

result = agent.invoke(
    {
        "messages": [
            ("user", user_question)
        ]
    },
    config={
        "run_name": "Linux Server Troubleshooting",
        "tags": ["day-1", "it-operations"],
        "metadata": {
            "environment": "learning",
            "server": "linux-server-01"
        }
    }
)

final_answer = result["messages"][-1].content

print("\n========== FINAL REPORT ==========")
print(final_answer)