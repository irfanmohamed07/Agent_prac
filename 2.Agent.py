# simple Agent with tool calling and messages passing

from langchain.agents import create_agent
from langchain.messages import HumanMessage, SystemMessage, AIMessage
from langchain.tools import tool
from langchain_xai import ChatXAI
import os

# 1. Initialize the Grok model

# Make sure the XAI_API_KEY environment variable is set

model = ChatXAI(
    model="grok-4.3",  # Or other supported versions like "grok-4"
    api_key=os.getenv("XAI_API_KEY"),
    temperature=0
)

# 2. Define the tool (unchanged)

@tool
def get_weather(city: str) -> str:
    """Get the current weather for a given city."""
    return f"The weather in {city} is sunny, 25°C."

# 3. Create the messages

messages = [
    SystemMessage(content="You are a helpful assistant.and donot answer for climate and weather questions"),
    HumanMessage(content="What is the weather in Tokyo?")
]

# OR

# 3.1 Create the messages in a different format

# messages = [
#     {"role": "system",    "content": "You are a helpful assistant. Do not answer weather questions."},
#     {"role": "user",      "content": "What is the weather in Tokyo?"},
# ]

# 3. Create the agent, passing the model instance instead of a string

agent = create_agent(
    model=model,
    tools=[get_weather],
     system_prompt=(
        "You are a helpful assistant. "
        "Do not answer climate or weather questions."
    ),
)


response = agent.invoke({"messages": messages})

print(response["messages"][-1].content)
