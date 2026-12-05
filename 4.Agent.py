# invoke, stream, batch

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import AIMessageChunk, HumanMessage
from langchain_xai import ChatXAI
import os


# simple tools
@tool
def get_weather(city: str) -> str:
    """Get the current weather for a given city."""
    return f"The weather in {city} is sunny, 25°C."

@tool
def add_numbers(a: int, b: int) -> int:
    """Add two numbers together."""
    return a + b

# initialize the model
llm = ChatXAI(
    model="grok-4.3",
    api_key=os.getenv("XAI_API_KEY"),
    temperature=0,
)

# create the agent

agent = create_agent(
    model=llm,
    tools=[get_weather, add_numbers],
    system_prompt="You are a helpful assistant.",
)

# invoke: one full answer

print("=== invoke ===")
response = agent.invoke({
    "messages": [HumanMessage(content="What is the weather in Tokyo?")]
})
print(response["messages"][-1].content)

# stream: print tokens as they arrive

print("\n=== stream ===")
for chunk, _metadata in agent.stream(
    {"messages": [HumanMessage(content="Introduce the Eiffel Tower in one sentence.")]},
    stream_mode="messages",
):
    if isinstance(chunk, AIMessageChunk) and chunk.content:
        print(chunk.content, end="", flush=True)
print()

# batch: several questions

print("\n=== batch ===")
questions = [
    "What is the capital of France?",
    "What is 2+2? Use the add_numbers tool.",
    "What is the largest planet in the solar system?",
]
responses = agent.batch([
    {"messages": [HumanMessage(content=q)]} for q in questions
])

for q, r in zip(questions, responses):
    print(f"Q: {q}\nA: {r['messages'][-1].content}\n")