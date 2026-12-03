
from langgraph.graph import StateGraph, MessagesState, START
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.checkpoint.memory import InMemorySaver



from langchain_core.messages import SystemMessage

from source.config import llm

from source.tools import (
    check_server_health,
    search_runbook
)


# 1. Register available tools
tools = [
    check_server_health,
    search_runbook
]


# 2. Connect OpenAI with tools
llm_with_tools = llm.bind_tools(tools)


# 3. Create Agent Node
def agent_node(state: MessagesState):

    print("\n[AGENT] Thinking...")

    response = llm_with_tools.invoke(
        [
            SystemMessage(
                content="""
                You are an IT Operations Assistant.

                Investigate Linux server issues.
                Use tools when required.
                Analyze results and provide recommendations.
                """
            )
        ] + state["messages"]
    )
    if response.tool_calls:
        for tool_call in response.tool_calls:
            print(f"\n[AGENT] Selected Tool: {tool_call['name']}")
        print(f"[AGENT] Tool Arguments: {tool_call['args']}")
    else:
        print("\n[AGENT] No more tools required.")
        
    return {"messages": [response]}


# 4. Create Tool Node
tool_node = ToolNode(tools)


# 5. Create StateGraph
builder = StateGraph(MessagesState)


# 6. Add Nodes, we have added two nodes
#agent: calls OpenAI
builder.add_node("agent", agent_node)
#tools: Execute python functions
builder.add_node("tools", tool_node)


# 7. Define workflow (This tells LangGraph to start execution at the agent node.)
builder.add_edge(START, "agent")

#conditional routing 
#This is where the decision happens.
#- If OpenAI requests a tool, LangGraph routes to tools.
# If OpenAI returns a normal response, LangGraph finishes.
builder.add_conditional_edges(
    "agent",
    tools_condition
)

#return to the agent (After executing a tool, LangGraph sends the result back to OpenAI.)
builder.add_edge("tools", "agent")


# Create in-memory checkpoint storage
memory = InMemorySaver()

# Compile agent with memory
agent = builder.compile(
    checkpointer=memory
)


print("LangGraph Agent initialized successfully!")
