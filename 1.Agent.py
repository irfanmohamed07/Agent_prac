# simple agent with tool calling 

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_xai import ChatXAI
import os

model = ChatXAI(model="grok-4.3", api_key=os.getenv("XAI_API_KEY"), temperature=0)

@tool
def get_weather(city: str) -> str:
    """Get the current weather for a given city."""
    return f"The weather in {city} is sunny, 25°C."

agent = create_agent(
    model=model,
    tools=[get_weather],
    system_prompt="You are a helpful assistant.",
)

# 👇 just a string
response = agent.invoke("What is the weather in Tokyo?")

print(response["messages"][-1].content)