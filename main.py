
from source.agent import agent

# Create a conversation ID
config = {
    "configurable": {
        "thread_id": "server-support-001"
    }
}

print("================================")
print("AI IT OPERATIONS ASSISTANT")
print("================================")

while True:

    user_question = input("\nYou: ")

    if user_question.lower() == "exit":
        print("Conversation ended.")
        break

    # Execute agent with memory
    result = agent.invoke(
        {
            "messages": [
                ("user", user_question)
            ]
        },
        config=config
    )

    # Display final response
    print("\nAI:", result["messages"][-1].content)
