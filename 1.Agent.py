#simple agent with tool calling and messages passing in a different format

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_xai import ChatXAI
import os

model = ChatXAI(model="grok-4.3", api_key=os.getenv("XAI_API_KEY"), temperature=0)

@tool
def get_weather(city: str) -> str:
    """Get the current weather for a given city."""
    return f"The weather in {city} is sunny, 25°C."

agent = create_agent(model=model, tools=[get_weather])   # no system_prompt

# Plain role/content dicts

# messages = [
#     {"role": "system", "content": "You are a helpful assistant. Do not answer weather questions."},
#     {"role": "user",   "content": "What is the weather in Tokyo?"},
# ]

# OR 
 messages = [
     SystemMessage(content="You are a helpful assistant. Do not answer weather questions."),
     HumanMessage(content="What is the weather in Tokyo?"),
 ]

response = agent.invoke({"messages": messages})
print(response["messages"][-1].content)