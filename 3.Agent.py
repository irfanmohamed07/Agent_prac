# Agent with custom model

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_openai import ChatOpenAI # because openai and custom model uses same structure.

@tool
def get_weather(city: str) -> str:
    """Get the current weather for a given city."""
    return f"The weather in {city} is sunny, 25°C."

llm = ChatOpenAI(
    base_url="http://localhost:8000/v1", # local model endpoint
    api_key="EMPTY",
    model="my-model",
    temperature=0,
)

agent = create_agent(
    model=llm,
    tools=[get_weather],
    system_prompt="You are a helpful assistant.",
)

answer = agent.invoke("What is the weather in Tokyo?")["messages"][-1].content
print(answer)


## OR
## Using Base chat model

# from typing import Any, List, Optional

# from langchain_core.language_models.chat_models import BaseChatModel
# from langchain_core.messages import AIMessage, BaseMessage
# from langchain_core.outputs import ChatGeneration, ChatResult
# from openai import OpenAI


# class LocalChatModel(BaseChatModel):
#     """Custom chat model wrapping a local OpenAI-compatible server."""

#     base_url: str = "http://localhost:8000/v1"
#     model_name: str = "my-model"
#     api_key: str = "EMPTY"
#     temperature: float = 0.0

#     @property
#     def _llm_type(self) -> str:
#         return "local-chat-model"

#     def _generate(
#         self,
#         messages: List[BaseMessage],
#         stop: Optional[List[str]] = None,
#         run_manager: Optional[Any] = None,
#         **kwargs: Any,
#     ) -> ChatResult:
#         # 1. Convert LangChain messages → OpenAI-style dicts
#         role_map = {"human": "user", "ai": "assistant", "system": "system", "tool": "tool"}
#         oai_messages = [
#             {"role": role_map.get(m.type, "user"), "content": m.content}
#             for m in messages
#         ]

#         # 2. Call the local server
#         client = OpenAI(base_url=self.base_url, api_key=self.api_key)
#         resp = client.chat.completions.create(
#             model=self.model_name,
#             messages=oai_messages,
#             temperature=self.temperature,
#             stop=stop,
#         )

#         # 3. Unwrap the reply text
#         text = resp.choices[0].message.content or ""

#         # 4. Wrap in LangChain's expected format
#         return ChatResult(
#             generations=[ChatGeneration(message=AIMessage(content=text))]
#         )


# # ---------- USE IT ----------
# if __name__ == "__main__":
#     llm = LocalChatModel(
#         base_url="http://localhost:8000/v1",
#         model_name="my-model",
#     )

#     reply = llm.invoke("Hello! What can you do?")
#     print(reply.content)          # 👈 prints the model's reply