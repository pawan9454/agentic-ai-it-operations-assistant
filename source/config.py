import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI


# Load environment variables from .env file
load_dotenv()

#Initialize the OpenAI LLM
llm = ChatOpenAI(
    model_name="gpt-4o-mini",
    temperature=0
)
print("OpenAI LLM initialized successfully!")
