# AI study agent

An agent that studies your PDF notes, quizzes you, tracks weak topics and plans revision.

Built with LangGraph (through LangChain's `create_agent`), MCP, ChromaDB, SQLite, Streamlit and Gemini.

## How it works
`app.py` → `agent.py` → `search_notes` (ChromaDB) and `mcp_server.py` (scores, weak topics, plan)

## Run it
Needs Python 3.11 or newer.

    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    cp .env.example .env             # add your key from Google AI Studio
    streamlit run app.py

The first upload downloads a small embedding model.

## Try it
Upload notes, then type: "My exam is on 2027-01-20. Quiz me on deadlocks."

## Test
    python -m pytest

## Limits
This is a single-user app: everyone using one deployment shares the notes and scores,
and hosted storage may reset on restart.
