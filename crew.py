"""
crew.py - Main Entry Point for CrewAI LinkedIn Content Writer

This is the orchestrator module that:
1. Loads configuration from config.yaml
2. Validates that Ollama is running
3. Creates agents and tasks
4. Assembles the Crew with a sequential workflow
5. Kicks off execution and prints the final result

Agentic AI Concepts Demonstrated:
- Multi-Agent Collaboration: Three agents work together on a shared goal
- Task Delegation: Each agent handles a specific part of the workflow
- Sequential Process: Tasks are executed in a defined order, passing context
- Tool Usage: The Research Agent uses DuckDuckGo for free web search
- Local LLM: Uses Ollama + Llama for fully local inference (zero API costs)
- Verbose Reasoning: Agents show their "thinking" in the terminal

Usage:
    python crew.py

No API keys required! Everything runs locally + free DuckDuckGo search.
"""

import sys
import os
import json
import urllib.request
import urllib.error

import yaml
from dotenv import load_dotenv
from crewai import Crew, Process
from pydantic import ValidationError

from agents import create_research_agent, create_writer_agent, create_reviewer_agent
from tasks import create_research_task, create_writing_task, create_review_task
from models import AppConfig, LinkedInPost


# ─────────────────────────────────────────────
# Configuration & Environment Setup
# ─────────────────────────────────────────────

def load_config() -> AppConfig:
    """Load and validate project configuration from config.yaml.

    Uses Pydantic's AppConfig model to ensure the topic is valid
    before starting the crew — fail fast with clear error messages.

    Returns:
        A validated AppConfig instance.
    """
    config_path = os.path.join(os.path.dirname(__file__), "config.yaml")

    if not os.path.exists(config_path):
        print(f"\n❌ ERROR: config.yaml not found at {config_path}")
        print("💡 Create a config.yaml with a 'topic' key.\n")
        sys.exit(1)

    with open(config_path, "r") as f:
        raw_config = yaml.safe_load(f) or {}

    try:
        config = AppConfig(**raw_config)
    except ValidationError as e:
        print("\n❌ ERROR: Invalid config.yaml:")
        for error in e.errors():
            field = error["loc"][0] if error["loc"] else "unknown"
            print(f"   • {field}: {error['msg']}")
        print()
        sys.exit(1)

    return config


def load_environment() -> None:
    """Load and validate environment variables from .env file.

    Checks that the Ollama server is reachable at the configured URL.
    No API keys are needed — both LLM and search are free.

    Raises:
        SystemExit: If Ollama is not running or unreachable.
    """
    # Load variables from .env file into os.environ
    load_dotenv()

    # ── Check Ollama is Running ──
    base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    try:
        urllib.request.urlopen(f"{base_url}/api/tags", timeout=5)
    except (urllib.error.URLError, OSError):
        print(f"\n❌ ERROR: Cannot connect to Ollama at {base_url}")
        print("\n💡 To fix this:")
        print("   1. Install Ollama: https://ollama.com/download")
        print("   2. Start the server: ollama serve")
        print("   3. Pull a model: ollama pull llama3:latest")
        print(f"   4. Ensure it's running on {base_url}\n")
        sys.exit(1)

    # ── Confirm Configuration ──
    model_name = os.getenv("OLLAMA_MODEL", "llama3:latest")
    print(f"\n   ✅ Ollama is running at {base_url}")
    print(f"   ✅ Using model: {model_name}")
    print(f"   ✅ Web search: DuckDuckGo (free, no key needed)")


# ─────────────────────────────────────────────
# Main Crew Assembly & Execution
# ─────────────────────────────────────────────

def run_crew(topic: str) -> str:
    """Assemble and run the CrewAI pipeline for a given topic.

    This function creates three agents, assigns them tasks, assembles
    a Crew with a sequential process, and kicks off execution.

    Args:
        topic: The subject to research and write a LinkedIn post about.

    Returns:
        The final LinkedIn post as a string.
    """
    print(f"\n{'='*60}")
    print(f"🚀 CrewAI LinkedIn Content Writer")
    print(f"   Powered by Ollama + Llama (100% free, 100% local)")
    print(f"{'='*60}")
    print(f"📝 Topic: {topic}")
    print(f"{'='*60}\n")

    # ── Step 1: Create Agents ──
    print("🤖 Initialising agents...")
    research_agent = create_research_agent()
    writer_agent = create_writer_agent()
    reviewer_agent = create_reviewer_agent()
    print("   ✅ Research Agent (Senior Research Analyst)")
    print("   ✅ Writer Agent (LinkedIn Content Writer)")
    print("   ✅ Reviewer Agent (Content Reviewer & Editor)\n")

    # ── Step 2: Create Tasks ──
    print("📋 Creating tasks...")
    research_task = create_research_task(agent=research_agent, topic=topic)
    writing_task = create_writing_task(agent=writer_agent, topic=topic)
    review_task = create_review_task(agent=reviewer_agent)
    print("   ✅ Research Task")
    print("   ✅ Writing Task")
    print("   ✅ Review Task\n")

    # ── Step 3: Assemble the Crew ──
    # The Crew brings agents and tasks together with a process type.
    # Process.sequential means tasks run in order: research → write → review
    print("🏗️  Assembling crew with sequential workflow...\n")
    crew = Crew(
        agents=[research_agent, writer_agent, reviewer_agent],
        tasks=[research_task, writing_task, review_task],
        process=Process.sequential,  # Tasks execute one after another
        verbose=True,                # Show agent reasoning in terminal
    )

    # ── Step 4: Kick Off Execution ──
    print(f"{'─'*60}")
    print("⚡ Starting crew execution...\n")
    result = crew.kickoff()

    return result


def _try_parse_linkedin_post(raw_output: str) -> LinkedInPost | None:
    """Attempt to parse the crew's raw output into a LinkedInPost model.

    The Reviewer Agent is instructed to return JSON matching the schema.
    This function extracts that JSON and validates it with Pydantic.

    If parsing fails (model didn't return valid JSON), returns None
    so we can gracefully fall back to displaying raw text.

    Args:
        raw_output: The raw string output from the crew.

    Returns:
        A validated LinkedInPost or None if parsing failed.
    """
    try:
        # Try to find JSON in the output (agent might wrap it in markdown)
        text = raw_output.strip()

        # Strip markdown code fences if present
        if "```json" in text:
            text = text.split("```json")[1].split("```")[0].strip()
        elif "```" in text:
            text = text.split("```")[1].split("```")[0].strip()

        # Find the JSON object boundaries
        start = text.find("{")
        end = text.rfind("}") + 1
        if start == -1 or end == 0:
            return None

        json_str = text[start:end]
        data = json.loads(json_str)
        return LinkedInPost(**data)

    except (json.JSONDecodeError, ValidationError, KeyError, IndexError):
        return None


def main() -> None:
    """Main entry point for the application."""
    # Load and validate environment (checks Ollama is running)
    load_environment()

    # Load topic from config.yaml (validated by Pydantic)
    config = load_config()
    topic = config.topic

    try:
        # Run the crew and get the final output
        result = run_crew(topic)
        raw_output = str(result)

        # Display the final result
        print(f"\n{'='*60}")
        print("✨ FINAL LINKEDIN POST")
        print(f"{'='*60}\n")

        # Try to parse the output as a structured LinkedInPost (Pydantic)
        post = _try_parse_linkedin_post(raw_output)

        if post:
            # Structured output — show formatted post with metadata
            print(post.formatted)
            print(f"\n📊 Word count: {post.word_count}")
            print(f"🏷️  Hashtags: {', '.join(post.hashtags)}")
        else:
            # Fallback — show raw output if JSON parsing failed
            print(raw_output)

        print(f"\n{'='*60}")
        print("✅ Done! Copy the post above and share it on LinkedIn.")
        print(f"{'='*60}\n")

    except Exception as e:
        print(f"\n❌ An error occurred during execution: {e}")
        print("💡 Common fixes:")
        print("   • Ensure Ollama is still running (ollama serve)")
        print("   • Check the model is pulled (ollama list)")
        print("   • Ensure you have internet connectivity for web search")
        sys.exit(1)


# ─────────────────────────────────────────────
# Script Entry Point
# ─────────────────────────────────────────────
if __name__ == "__main__":
    main()
