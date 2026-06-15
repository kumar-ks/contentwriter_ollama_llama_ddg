"""
models.py - Pydantic Models for CrewAI LinkedIn Content Writer

This module defines structured data models using Pydantic for:
1. Configuration validation (AppConfig)
2. Structured agent output (LinkedInPost, ResearchFindings)

Why Pydantic?
- Type safety: Catches invalid data early with clear error messages
- Validation: Ensures fields meet constraints (e.g., max word count)
- Serialisation: Easy conversion to/from JSON and dictionaries
- Documentation: Models serve as self-documenting schemas
- CrewAI integration: Tasks can use `output_pydantic` to get structured results
"""

from pydantic import BaseModel, Field, field_validator


# ─────────────────────────────────────────────
# Configuration Model
# ─────────────────────────────────────────────

class AppConfig(BaseModel):
    """Validated configuration loaded from config.yaml.

    Instead of trusting raw YAML data, this model ensures all required
    fields are present and correctly typed before the app runs.
    """

    topic: str = Field(
        ...,
        min_length=5,
        max_length=200,
        description="The topic to research and write a LinkedIn post about.",
    )

    @field_validator("topic")
    @classmethod
    def topic_must_not_be_placeholder(cls, v: str) -> str:
        """Reject obvious placeholder values."""
        placeholders = {"your topic here", "topic", "example", "test"}
        if v.strip().lower() in placeholders:
            raise ValueError(
                f"Please provide a real topic, not a placeholder like '{v}'"
            )
        return v.strip()


# ─────────────────────────────────────────────
# Structured Output Models
# ─────────────────────────────────────────────

class ResearchFindings(BaseModel):
    """Structured output from the Research Agent.

    Forces the agent to return organised findings rather than
    unstructured prose, making it easier for the Writer Agent to consume.
    """

    topic: str = Field(
        ...,
        description="The topic that was researched.",
    )
    key_findings: list[str] = Field(
        ...,
        min_length=3,
        max_length=10,
        description="List of 3-10 key findings from the research.",
    )
    statistics: list[str] = Field(
        default_factory=list,
        description="Relevant statistics or data points found.",
    )
    sources: list[str] = Field(
        default_factory=list,
        description="URLs or names of sources referenced.",
    )
    summary: str = Field(
        ...,
        min_length=50,
        description="A concise summary paragraph of the research.",
    )


class LinkedInPost(BaseModel):
    """Structured output from the Writer/Reviewer Agent.

    Ensures the final LinkedIn post has all the required components
    and meets platform best practices (length, hashtags, etc.).
    """

    hook: str = Field(
        ...,
        min_length=10,
        max_length=150,
        description="The attention-grabbing first line of the post.",
    )
    body: str = Field(
        ...,
        min_length=50,
        description="The main content of the post with key insights.",
    )
    call_to_action: str = Field(
        ...,
        min_length=10,
        description="A closing question or CTA to drive engagement.",
    )
    hashtags: list[str] = Field(
        ...,
        min_length=3,
        max_length=7,
        description="3-7 relevant hashtags (without # prefix).",
    )

    @field_validator("hashtags")
    @classmethod
    def strip_hash_prefix(cls, v: list[str]) -> list[str]:
        """Remove # prefix if the agent includes it."""
        return [tag.lstrip("#").strip() for tag in v]

    @property
    def formatted(self) -> str:
        """Return the full post formatted for LinkedIn."""
        tags = " ".join(f"#{tag}" for tag in self.hashtags)
        return f"{self.hook}\n\n{self.body}\n\n{self.call_to_action}\n\n{tags}"

    @property
    def word_count(self) -> int:
        """Total word count of the post."""
        return len(self.formatted.split())
