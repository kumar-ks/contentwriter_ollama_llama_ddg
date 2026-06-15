"""
agents.py - Agent Definitions for CrewAI LinkedIn Content Writer

This module defines three AI agents that collaborate to produce a LinkedIn post:
1. Research Agent - Gathers information on the given topic
2. Writer Agent  - Converts research findings into a LinkedIn post
3. Reviewer Agent - Polishes the final content for clarity and professionalism

Each agent has a specific role, goal, and backstory that guides its behaviour.

LLM: All agents use a local Llama model via Ollama (no cloud API needed).

Note: Web search is disabled due to corporate network restrictions.
The Research Agent uses the LLM's built-in knowledge instead.
To enable web search, uncomment the DuckDuckGo tool section below.
"""

import os

from crewai import Agent, LLM

# ─────────────────────────────────────────────
# Web Search Tool (OPTIONAL — uncomment if your network allows it)
# ─────────────────────────────────────────────
# Uncomment the lines below if DuckDuckGo is accessible on your network:
#
# from crewai.tools import tool
# from langchain_community.tools import DuckDuckGoSearchRun
#
# _ddg_search = DuckDuckGoSearchRun()
#
# @tool("Web Search")
# def web_search_tool(query: str) -> str:
#     """Search the internet for information on a given query."""
#     return _ddg_search.run(query)
#
# Then add `tools=[web_search_tool]` to the Research Agent below.


# ─────────────────────────────────────────────
# LLM Configuration (Ollama / Llama)
# ─────────────────────────────────────────────

def get_ollama_llm() -> LLM:
    """Create a CrewAI LLM instance pointing to the local Ollama server.

    Reads the model name and base URL from environment variables so you
    can swap models without changing code.

    Returns:
        A CrewAI LLM configured to use Ollama locally.
    """
    model_name = os.getenv("OLLAMA_MODEL", "llama3:latest")
    base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")

    return LLM(
        model=f"ollama/{model_name}",
        base_url=base_url,
        temperature=0.7,
    )


# ─────────────────────────────────────────────
# Agent Factory Functions
# ─────────────────────────────────────────────

def create_research_agent() -> Agent:
    """Create the Research Agent responsible for gathering topic information.

    This agent uses its built-in knowledge to compile key findings,
    statistics, and developments on the given topic.
    """
    return Agent(
        role="Senior Research Analyst",
        goal=(
            "Provide accurate and relevant information about the given topic. "
            "Focus on key facts, statistics, trends, and expert opinions. "
            "Use your extensive knowledge to compile comprehensive findings."
        ),
        backstory=(
            "You are a seasoned research analyst with 15 years of experience in "
            "technology and business research. You have deep knowledge across "
            "many domains including cloud computing, AI/ML, DevOps, and enterprise "
            "technology. You distill complex information into clear, actionable insights."
        ),
        tools=[],  # No web search (blocked by corporate network)
        llm=get_ollama_llm(),
        verbose=True,
        allow_delegation=False,
    )


def create_writer_agent() -> Agent:
    """Create the Writer Agent responsible for crafting a LinkedIn post.

    This agent takes research findings and transforms them into an engaging,
    professional LinkedIn post with proper formatting and a call-to-action.
    """
    return Agent(
        role="LinkedIn Content Writer",
        goal=(
            "Create an engaging, professional LinkedIn post that educates the audience, "
            "sparks conversation, and positions the author as a thought leader. "
            "Keep it concise (under 300 words) with a hook, body, and call-to-action."
        ),
        backstory=(
            "You are a top-tier content strategist who has helped Fortune 500 "
            "executives grow their LinkedIn following. You understand the platform's "
            "algorithm and write posts that get high engagement. Your writing style "
            "is clear, punchy, and professional with strategic use of emojis and "
            "line breaks for readability."
        ),
        tools=[],
        llm=get_ollama_llm(),
        verbose=True,
        allow_delegation=False,
    )


def create_reviewer_agent() -> Agent:
    """Create the Reviewer Agent responsible for quality-checking the content.

    This agent reviews the LinkedIn post for grammar, clarity, tone,
    and overall professionalism before final delivery.
    """
    return Agent(
        role="Content Reviewer & Editor",
        goal=(
            "Review and improve the LinkedIn post for grammar, clarity, tone, "
            "and professionalism. Ensure it is error-free, engaging, and ready "
            "to publish. Preserve the original voice while enhancing quality."
        ),
        backstory=(
            "You are a meticulous editor with a background in journalism and "
            "corporate communications. You have an eagle eye for grammatical errors, "
            "awkward phrasing, and tone inconsistencies. You ensure every piece of "
            "content meets publication-ready standards while maintaining authenticity."
        ),
        tools=[],
        llm=get_ollama_llm(),
        verbose=True,
        allow_delegation=False,
    )
