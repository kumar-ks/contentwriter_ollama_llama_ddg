"""
tasks.py - Task Definitions for CrewAI LinkedIn Content Writer

This module defines the tasks assigned to each agent in the crew.
Tasks describe WHAT needs to be done, while agents describe WHO does it.

The sequential workflow is:
1. Research Task  → Research Agent gathers information
2. Writing Task   → Writer Agent creates the LinkedIn post
3. Review Task    → Reviewer Agent polishes the final output (→ JSON for LinkedInPost)

Pydantic Integration:
- The review task instructs the agent to return JSON matching the LinkedInPost schema
- We parse and validate the output in crew.py using Pydantic after execution
- This approach works reliably with local Ollama models
"""

from crewai import Task, Agent


def create_research_task(agent: Agent, topic: str) -> Task:
    """Create a research task for the given topic.

    Args:
        agent: The Research Agent that will execute this task.
        topic: The subject to research (e.g., "Benefits of Kubernetes in MLOps").

    Returns:
        A Task object with detailed instructions for web research.
    """
    return Task(
        description=(
            f"Conduct comprehensive research on the following topic:\n\n"
            f"'{topic}'\n\n"
            f"Using your expert knowledge, provide detailed findings including:\n"
            f"1. Key facts and definitions about {topic}\n"
            f"2. Recent trends and developments (2024-2025)\n"
            f"3. Statistics or data points that support the topic\n"
            f"4. Expert opinions or notable quotes\n"
            f"5. Real-world use cases or examples\n\n"
            f"IMPORTANT: Stay focused on '{topic}' — do not drift to unrelated subjects.\n\n"
            f"Provide a well-structured summary of your findings that a content "
            f"writer can use to create an engaging LinkedIn post."
        ),
        expected_output=(
            "A structured research summary with at least 5 key findings, "
            "relevant statistics, and real-world examples related to the topic."
        ),
        agent=agent,
    )


def create_writing_task(agent: Agent, topic: str) -> Task:
    """Create a writing task to produce a LinkedIn post.

    Args:
        agent: The Writer Agent that will execute this task.
        topic: The subject of the LinkedIn post.

    Returns:
        A Task object with detailed instructions for content creation.
    """
    return Task(
        description=(
            f"Using the research findings provided, write a professional LinkedIn "
            f"post about:\n\n"
            f"'{topic}'\n\n"
            f"Guidelines for the post:\n"
            f"1. Start with a compelling hook (first line that grabs attention)\n"
            f"2. Use short paragraphs (1-2 sentences each) for readability\n"
            f"3. Include 2-3 key insights from the research\n"
            f"4. Add relevant emojis sparingly for visual appeal\n"
            f"5. End with a thought-provoking question or call-to-action\n"
            f"6. Include 3-5 relevant hashtags at the end\n"
            f"7. Keep total length under 300 words\n"
            f"8. Maintain a professional yet conversational tone"
        ),
        expected_output=(
            "A publish-ready LinkedIn post under 300 words with a hook, "
            "key insights, call-to-action, and relevant hashtags."
        ),
        agent=agent,
    )


def create_review_task(agent: Agent) -> Task:
    """Create a review task to polish the LinkedIn post.

    The task instructs the agent to return JSON matching the LinkedInPost
    Pydantic schema. We validate this output after crew execution in crew.py.

    Args:
        agent: The Reviewer Agent that will execute this task.

    Returns:
        A Task object requesting structured JSON output.
    """
    return Task(
        description=(
            "Review and improve the LinkedIn post created by the Writer Agent.\n\n"
            "Your review should check for:\n"
            "1. Grammar and spelling errors\n"
            "2. Clarity and flow of ideas\n"
            "3. Professional tone consistency\n"
            "4. Engagement potential (will people like/comment/share?)\n"
            "5. Proper use of hashtags\n"
            "6. Overall readability and formatting\n\n"
            "Make necessary improvements while preserving the original voice "
            "and message.\n\n"
            "IMPORTANT: Return your final output as a JSON object with exactly "
            "these fields:\n"
            '{\n'
            '  "hook": "the attention-grabbing first line",\n'
            '  "body": "the main content with key insights (use \\n for line breaks)",\n'
            '  "call_to_action": "a closing question or call-to-action",\n'
            '  "hashtags": ["tag1", "tag2", "tag3"]\n'
            '}\n\n'
            "Include 3-5 hashtags without the # prefix."
        ),
        expected_output=(
            'A valid JSON object with keys: "hook", "body", "call_to_action", "hashtags".'
        ),
        agent=agent,
    )
