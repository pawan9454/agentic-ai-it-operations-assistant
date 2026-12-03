from langchain_core.tools import tool

# Tool1 : check server health
@tool
def check_server_health(server_name: str) -> str:
    #This is Docstring for the tool, Langchain uses this description when exposing the toll to the LLM. The description should be clear and concise, explaining what the tool does and how to use it.The LLM uses the description to understand when the tool is relevant.
    """
    Check the CPU, memory, and disk usage of linux servers. 
    """
    return f"""
    Server: {server_name}
    CPU Usage: 75%
    Memory Usage: 88%
    Disk Usage: 95%
    Status: Critical
    """

# Tool 2: Search troubleshooting runbook
@tool
def search_runbook(issue: str) -> str:
    """
    Search IT troubleshooting runbook
    for a given issue.
    """

    runbooks = {
        "cpu": "Use top and ps aux to identify processes consuming high CPU.",
        "memory": "Use free -h and ps aux --sort=-%mem to investigate memory.",
        "disk": "Use df -h and du -sh to identify disk space consumption.",
        "network": "Use ping, traceroute and ss -tulnp to troubleshoot connectivity."
    }

    issue = issue.lower()

    for keyword, solution in runbooks.items():

        if keyword in issue:
            return solution

    return "No matching troubleshooting instructions found."
