# 🧠 AutoMind

**AGI-Inspired Autonomous Research Agent** with Planning, Tool Calling, Memory and Self-Correction.

AutoMind takes a research topic, plans what to search, searches the web, writes a structured report, and then critiques its own report before finalizing it. If the critic finds unsupported claims, the report is rewritten automatically.

## How It Works

```
Topic -> Planner -> Executor -> Writer -> Critic
                                              |
                                    APPROVED -> Final Report
                                    REJECTED -> Rewrite (max 2 attempts)
```

| Agent | Role |
|---|---|
| **Planner** | Breaks the topic into 4 focused search queries |
| **Executor** | Searches the web for each query using DuckDuckGo |
| **Writer** | Writes a structured report from the collected notes |
| **Critic** | Verifies the report against the notes and rejects unsupported claims |

## Key Features

- **Autonomous Planning** - the agent decides what to research, not the user
- **Tool Calling** - live web search through DuckDuckGo
- **Self-Correction Loop** - critic feedback is fed back to the writer
- **Persistent Memory** - past reports are stored and retrieved with TF-IDF + cosine similarity
- **Loop Safety** - maximum 2 rewrite attempts to prevent infinite loops
- **Downloadable Report** - export the final report as Markdown

## Tech Stack

- **LangGraph** - multi-agent orchestration and conditional routing
- **LangChain + Gemini** - LLM integration
- **DuckDuckGo Search (ddgs)** - web search tool
- **scikit-learn** - TF-IDF based memory retrieval
- **Streamlit** - user interface

## Project Structure

```
AutoMind/
├── app.py              # Streamlit UI
├── requirements.txt
├── .env.example
├── src/
│   ├── agents.py       # Planner, Executor, Writer, Critic
│   ├── graph.py        # LangGraph workflow
│   ├── tools.py        # Web search tool
│   └── memory.py       # TF-IDF memory
└── data/               # Saved reports
```

## Run Locally

```bash
git clone https://github.com/shiv2899/AutoMind.git
cd AutoMind
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Create a `.env` file in the root folder:

```
GOOGLE_API_KEY=your_gemini_api_key_here
```

Then run:

```bash
python -m streamlit run app.py
```

## Why This Project

Most LLM apps are single-prompt chatbots. AutoMind demonstrates the core building blocks of agentic AI: planning, tool use, memory and self-verification, orchestrated as a stateful graph instead of a single call.

## Future Improvements

- Add PDF export for generated reports
- Add source citations with verified URLs
- Support multiple research tools such as Wikipedia and arXiv
- Replace TF-IDF memory with embedding-based vector search

## License

This project is licensed under the MIT License.
