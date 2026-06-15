# 🤖 CrewAI LinkedIn Content Writer (Ollama + Llama)

A beginner-friendly **Agentic AI** demo that uses [CrewAI](https://www.crewai.com/) and a **local Llama model via Ollama** to orchestrate multiple AI agents working together to research a topic and produce a professional LinkedIn post.

**🔑 Zero API keys required** — LLM runs locally via Ollama, web search uses free DuckDuckGo.

---

## 📖 What This Project Demonstrates

| Agentic AI Concept | How It's Used Here |
|---|---|
| **Multi-Agent Collaboration** | Three specialised agents (Research, Writer, Reviewer) work on a shared goal |
| **Task Delegation** | Each agent owns a distinct task aligned with its expertise |
| **Sequential Workflow** | Tasks execute in order — research → writing → review — with context passed between them |
| **Tool Usage** | The Research Agent uses DuckDuckGo to search the internet (free, no key) |
| **Local LLM Inference** | All agent reasoning is powered by Ollama + Llama (fully local, free) |
| **Verbose Reasoning** | Agent "thinking" is printed to the terminal so you can observe decision-making |

---

## 🏗️ Project Structure

```
CrewAI-ContentWriter/
│
├── agents.py          # Agent definitions (Research, Writer, Reviewer) + Ollama LLM config
├── tasks.py           # Task definitions for each agent
├── crew.py            # Main orchestrator — assembles crew and runs pipeline
├── .env.example       # Template for environment variables
├── .env               # Your actual config (git-ignored)
├── requirements.txt   # Python dependencies
├── .gitignore         # Keeps secrets out of git
└── README.md          # This file
```

---

## ⚙️ Prerequisites

- **Python 3.12+**
- **Ollama** installed and running ([download here](https://ollama.com/download))
- A **Llama model** pulled locally (e.g., `llama3.1:8b`)
- **8 GB RAM minimum** (16 GB recommended for smooth inference)
- Internet connection (for DuckDuckGo web search)

> **No API keys needed!** Both the LLM and web search are completely free.

---

## 🚀 Setup & Installation

### 1. Install Ollama

Download from [ollama.com/download](https://ollama.com/download) and install for your OS.

### 2. Pull the Llama model

```bash
ollama pull llama3.1:8b
```

> Other supported models: `llama3.2:3b` (faster, less accurate), `mistral:7b`, `qwen2.5:14b` (better reasoning, needs more RAM)

### 3. Verify Ollama is running

```bash
ollama list
# Should show llama3.1:8b in the list
```

### 4. Clone the repository

```bash
git clone <your-repo-url>
cd CrewAI-ContentWriter
```

### 5. Create a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate   # macOS/Linux
# .venv\Scripts\activate    # Windows
```

### 6. Install dependencies

```bash
pip install -r requirements.txt
```

### 7. Configure environment variables (optional)

```bash
cp .env.example .env
```

The defaults work out of the box. Only edit `.env` if you want to change the model:

```
OLLAMA_MODEL=llama3.1:8b
OLLAMA_BASE_URL=http://localhost:11434
```

> No API keys to configure — everything is free!

### 8. Run the project

```bash
python crew.py
```

---

## 🔑 API Keys

**None required!** This project is 100% free to run:

| Component | Cost | Key Needed? |
|---|---|---|
| LLM (Ollama + Llama) | Free | ❌ No |
| Web Search (DuckDuckGo) | Free | ❌ No |

Everything runs locally on your machine with free web search. No sign-ups, no credit cards, no rate limits.

---

## 📋 Expected Output

When you run the project, you'll see verbose agent reasoning followed by the final post:

```
   ✅ Ollama is running at http://localhost:11434
   ✅ Using model: llama3.1:8b
   ✅ Web search: DuckDuckGo (free, no key needed)

============================================================
🚀 CrewAI LinkedIn Content Writer (Powered by Ollama + Llama)
============================================================
📝 Topic: Benefits of Kubernetes in MLOps
============================================================

🤖 Initialising agents...
   ✅ Research Agent (Senior Research Analyst)
   ✅ Writer Agent (LinkedIn Content Writer)
   ✅ Reviewer Agent (Content Reviewer & Editor)

📋 Creating tasks...
   ✅ Research Task
   ✅ Writing Task
   ✅ Review Task

🏗️  Assembling crew with sequential workflow...

────────────────────────────────────────────────────────────
⚡ Starting crew execution...

[Agent: Senior Research Analyst] Searching for "Benefits of Kubernetes in MLOps"...
[Agent: Senior Research Analyst] Found 5 key insights...
[Agent: LinkedIn Content Writer] Crafting engaging post...
[Agent: Content Reviewer & Editor] Reviewing for clarity...

============================================================
✨ FINAL LINKEDIN POST
============================================================

🚀 Kubernetes isn't just for DevOps anymore.

It's quietly becoming the backbone of modern MLOps — and here's why
teams deploying ML at scale are making the switch:

📦 Reproducibility at Scale
Kubernetes ensures every model training run and inference job executes
in an identical containerised environment. No more "it works on my
machine" for ML pipelines.

⚡ Auto-Scaling for Training Jobs
GPU-intensive workloads can scale up during training and scale down
to zero when idle — optimising cloud costs by up to 60%.

🔄 Seamless CI/CD for Models
With tools like Kubeflow and Argo Workflows, teams ship model updates
as confidently as they ship application code.

The companies winning at AI aren't just building better models.
They're building better infrastructure to deliver those models reliably.

What's your biggest challenge deploying ML in production? 👇

#MLOps #Kubernetes #MachineLearning #AI #DevOps

============================================================
✅ Done! Copy the post above and share it on LinkedIn.
============================================================
```

> **Note:** Actual output will vary on each run. Local models may take 30-120 seconds depending on your hardware.

---

## 🧠 Agentic AI Concepts Explained

### What is Agentic AI?
Agentic AI refers to AI systems that can **autonomously plan, reason, and act** to achieve goals — often collaborating with other agents. Unlike a simple chatbot prompt, agents can use tools, delegate work, and iterate on outputs.

### Key Concepts in This Project

- **Agents** — Autonomous entities with a role, goal, and backstory that guide their behaviour
- **Tasks** — Specific assignments given to agents, with clear descriptions and expected outputs
- **Tools** — External capabilities (like web search) that agents can invoke during execution
- **Crew** — The orchestration layer that coordinates agents, tasks, and workflow order
- **Sequential Process** — Tasks are executed one after another, with each task's output feeding the next
- **Local LLM** — All reasoning happens on your machine via Ollama, ensuring privacy and zero cost

### Why Ollama + Llama?
- **Free** — No API costs, no usage limits
- **Private** — Your data never leaves your machine
- **Fast iteration** — No rate limits, experiment as much as you want
- **Open source** — Full transparency into the model weights and behaviour

---

## 🔧 Customisation

### Change the Topic
Edit `crew.py` and modify the `topic` variable:

```python
topic = "Your custom topic here"
```

### Make It Interactive
Replace the hardcoded topic with user input:

```python
topic = input("Enter a topic for your LinkedIn post: ")
```

### Use a Different Model
Edit your `.env` file:

```bash
# Smaller & faster (good for testing)
OLLAMA_MODEL=llama3.2:3b

# Better reasoning (needs 16GB+ RAM)
OLLAMA_MODEL=qwen2.5:14b

# Mistral alternative
OLLAMA_MODEL=mistral:7b
```

---

## 🚀 Future Enhancements

### For Learning
- Add a **Scheduler Agent** that determines the best time to post
- Integrate **LangSmith** or **LangFuse** for observability and tracing
- Add memory so agents learn from previous posts
- Support multiple output formats (Twitter thread, blog post, newsletter)
- Try different local models and compare output quality

### For Enterprise Use Cases
- **Streamlit/Gradio UI** — Build a web interface for non-technical users
- **Database Integration** — Store generated posts and research in PostgreSQL
- **Approval Workflow** — Add a human-in-the-loop step before publishing
- **Multi-Platform Publishing** — Auto-post to LinkedIn, Twitter, Medium via APIs
- **Analytics Feedback Loop** — Use post engagement data to improve future content
- **RAG Integration** — Connect to internal knowledge bases for company-specific content
- **Role-Based Access** — Different teams generate content with different brand voices
- **GPU Acceleration** — Deploy Ollama on a GPU server for faster inference

---

## 🖥️ Optional: Streamlit UI

To add a simple web interface, create `app.py`:

```python
"""Optional Streamlit UI for the CrewAI LinkedIn Content Writer."""
import streamlit as st
from crew import load_environment, run_crew

load_environment()

st.title("🤖 CrewAI LinkedIn Content Writer")
st.markdown("Powered by **Ollama + Llama** (fully local, free)")
st.markdown("Enter a topic and let AI agents research & write a LinkedIn post for you.")

topic = st.text_input("Topic", placeholder="e.g., Benefits of Kubernetes in MLOps")

if st.button("Generate Post", type="primary"):
    if not topic.strip():
        st.warning("Please enter a topic.")
    else:
        with st.spinner("Agents are working... (this may take 1-2 minutes locally)"):
            result = run_crew(topic)
        st.success("Done!")
        st.markdown("### 📝 Your LinkedIn Post")
        st.text_area("Copy this post:", value=result, height=400)
```

Install Streamlit and run:

```bash
pip install streamlit
streamlit run app.py
```

---

## 📄 License

This project is for educational purposes. Feel free to use and modify it.

---

## 🙋 Troubleshooting

| Issue | Solution |
|---|---|
| `Cannot connect to Ollama` | Run `ollama serve` in a separate terminal |
| `Model not found` | Run `ollama pull llama3.1:8b` to download the model |
| `DuckDuckGo rate limited` | Wait a few seconds and retry — DDG occasionally throttles |
| `Slow responses (>2 min)` | Try a smaller model: `OLLAMA_MODEL=llama3.2:3b` |
| `Out of memory` | Close other apps or use a smaller model |
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` again |
| `Python version error` | Ensure you're using Python 3.12+ (`python --version`) |

---

## 🔗 Resources

- [CrewAI Documentation](https://docs.crewai.com/)
- [Ollama](https://ollama.com/)
- [Llama Models](https://ollama.com/library/llama3.1)
- [DuckDuckGo Search](https://duckduckgo.com/)
- [CrewAI + Ollama Integration](https://docs.crewai.com/en/concepts/llms)
