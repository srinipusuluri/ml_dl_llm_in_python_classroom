# ML · Deep Learning · LLM — Zero-to-Practice

An interactive classroom: 60 short lessons from machine learning to LLMs, LangChain/LangGraph/LangSmith and Claude Code. Every lesson has a plain-English explanation, **editable code with purple comments that explain each step**, and a "Remember this" box.

**Live site:** https://srinipusuluri.github.io/ml_dl_llm_in_python_classroom/

## Four ways to run the code (pick the easiest for you)

| Way | What to do | Needs |
|---|---|---|
| **In the browser** | Open the live site and press **▶ Run this code** | Internet (first run only) |
| **Google Colab** | Press **Open in Google Colab** on any lesson, or use `notebooks/` below | A Google account |
| **On your computer** | `pip install -r requirements.txt` then `python run_all.py` (or `python 21_.../21_xxx.py`) | Python 3.10+ |
| **VS Code (web)** | https://vscode.dev/github/srinipusuluri/ml_dl_llm_in_python_classroom to read and edit the files. The web editor cannot run code, so use Colab, GitHub Codespaces or a local Python to execute | Browser |

## What is covered

| Section | Lessons | Folder |
|---|---|---|
| 1. Machine learning | 1-15 | `01_machine_learning/` |
| 2. Deep learning | 16-28 | `02_deep_learning/` |
| 3. Large language models | 29-45 | `03_large_language_models/` |
| 4. LangChain, LangGraph and LangSmith | 46-50 | `04_langchain_langgraph_langsmith/` |
| 5. Claude Code (agent loop, CLAUDE.md memory, skills, hooks, subagents, MCP, permissions, Agent SDK, Claude API, headless/CI) | 51-60 | `05_claude_code/` |

## Repository layout

```
index.html                       the classroom (GitHub Pages serves this)
01_machine_learning/ ... 05_claude_code/
    NN_lesson_name.py            runnable example, same code as the lesson page
    NN_lesson_name_real_library.py|md   the real library / CLI / config version (reference)
notebooks/<section>/NN_lesson_name.ipynb   Colab notebook for each lesson
requirements.txt                 numpy, scikit-learn, pandas (lessons 1-45)
requirements-extra.txt           optional: anthropic, langchain, langgraph, langsmith, claude-agent-sdk, mcp
run_all.py                       runs every example and prints PASS / FAIL
```

Lessons 46-60 run small pure-Python versions of each idea (no API key needed). The `_real_library` files show the real package, command or config file; those need the packages in `requirements-extra.txt` and, for LLM calls, an `ANTHROPIC_API_KEY`.

---

By [Srini Pusuluri](https://github.com/srinipusuluri)
