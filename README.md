# AI Agents

Small, readable examples of a LangChain agent that uses **Grok (xAI)** and a tool.

This repo is for learning. Each file is a complete script you can run and change.

## What you will see

The agent gets a question, decides whether it needs a tool, calls the tool if it does, then answers.

In these examples the tool is fake weather:

> “The weather in Tokyo is sunny, 25°C.”

The interesting part is the loop: **model → tool → model**, not the weather itself.

## Files

| File | What it shows |
| --- | --- |
| `1.Agent.py` | Smallest version. System prompt on the agent. You pass a plain question string. |
| `2.Agent.py` | Same agent, but you pass a message list (`SystemMessage`, `HumanMessage`, or dicts with `role` / `content`). |

You do **not** call `bind_tools` yourself. `create_agent(..., tools=[...])` attaches the tools and runs them when the model asks.

## Setup

You need **Python 3.12** (see `.python-version`) and an [xAI API key](https://console.x.ai/).

```bash
cd AiAgents
uv sync
```

Put your key in a `.env` file in the project root (this file is gitignored):

```env
XAI_API_KEY=xai-your-key-here
```

Python does not load `.env` by itself. Either export it in the shell:

```bash
export XAI_API_KEY="xai-your-key-here"
```

or load it in the script with `python-dotenv` (`load_dotenv()` before you create `ChatXAI`).

If the key is missing you will get:

> xAI API key is not set

## Run

```bash
uv run python 1.Agent.py
uv run python 2.Agent.py
```

`1.Agent.py` should print an answer about Tokyo weather.

## How the agent is built

Both scripts follow the same four steps.

1. **Model** — `ChatXAI` with `grok-4.3` and your API key.
2. **Tool** — a Python function with `@tool` and a docstring. The docstring is what the model reads.
3. **Agent** — `create_agent(model=..., tools=[...], system_prompt=...)`.
4. **Invoke** — send a user question and print the last message.

`create_agent` does two jobs with `tools=`:

- show the model the tool list (this is `bind_tools` under the hood)
- actually run `get_weather` when the model requests it

Call `model.bind_tools([...])` only if you skip `create_agent` and want to execute tool calls yourself.

## Passing messages

`create_agent` expects agent **state**: a dict with a `messages` key (or, in the simple case, a string that LangChain turns into a user message).

**Simple (file 1):**

```python
agent.invoke("What is the weather in Tokyo?")
```

**Explicit messages (file 2):**

```python
agent.invoke({
    "messages": [
        HumanMessage(content="What is the weather in Tokyo?"),
    ]
})
```

Dicts work the same way:

```python
{"role": "user", "content": "What is the weather in Tokyo?"}
```

Do **not** pass a bare list:

```python
agent.invoke(messages)  # wrong — Expected dict
```

### System prompt

Pick one place for the system text:

- `system_prompt=` on `create_agent`, and only user messages in `invoke`, or
- a `SystemMessage` (or `{"role": "system", ...}`) inside `messages`, and no `system_prompt`

If you set both, the model can get two system instructions.

## Adding another tool

Pass every tool in one list. The model chooses which one to call.

```python
@tool
def is_even(n: int) -> str:
    """Return whether an integer is even."""
    return "even" if n % 2 == 0 else "odd"

agent = create_agent(
    model=model,
    tools=[get_weather, is_even],
    system_prompt="You are a helpful assistant.",
)
```

## Project notes

- Package name: `aiagents` (`pyproject.toml`)
- Main libraries: `langchain`, `langchain-xai`
- Secrets stay in `.env`; they are not committed

When you are ready, replace `get_weather` with a real API and keep the same agent pattern.
