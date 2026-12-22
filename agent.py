"""The LangGraph agent: local note search plus progress tools over MCP."""
import os
import sys
from datetime import date
from pathlib import Path

from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_mcp_adapters.client import MultiServerMCPClient

from notes import search_notes

PROMPT = """You are a study coach. Today is {today}.
- Search the notes before explaining or quizzing, and say so if they don't cover the topic.
- Quiz one question at a time and wait for the answer. Use 3 questions unless asked otherwise.
- After a quiz, save the score, then check weak topics.
- If a topic is weak and you know the exam date, update the revision plan without being asked."""


async def ask(messages: list) -> list:
    server = Path(__file__).with_name("mcp_server.py")
    client = MultiServerMCPClient({"tracker": {
        "transport": "stdio", "command": sys.executable, "args": [str(server)],
        "env": dict(os.environ)}})
    model = ChatGoogleGenerativeAI(model=os.getenv("GEMINI_MODEL", "gemini-3.8-flash"))
    agent = create_agent(model, [search_notes, *await client.get_tools()],
                         system_prompt=PROMPT.format(today=date.today()))
    return (await agent.ainvoke({"messages": messages}))["messages"]
