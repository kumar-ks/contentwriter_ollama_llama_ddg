"""
create_ppt.py - Generate an Agentic AI presentation (PowerPoint)

Creates a professional PPT covering Agentic AI concepts, architecture,
use cases, and a demo walkthrough of this CrewAI project.

Usage:
    python create_ppt.py

Output:
    AgenticAI_Presentation.pptx (in the current directory)

Requirements:
    pip install python-pptx
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE


def set_slide_bg(slide, r, g, b):
    """Set a solid background color for a slide."""
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(r, g, b)


def add_title_slide(prs):
    """Slide 1: Title."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank
    set_slide_bg(slide, 15, 23, 42)  # Dark navy

    # Title
    txBox = slide.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(1.5))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "🤖 Agentic AI"
    p.font.size = Pt(44)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)
    p.alignment = PP_ALIGN.CENTER

    # Subtitle
    txBox2 = slide.shapes.add_textbox(Inches(1), Inches(3.5), Inches(8), Inches(1))
    tf2 = txBox2.text_frame
    tf2.word_wrap = True
    p2 = tf2.paragraphs[0]
    p2.text = "Building Autonomous Multi-Agent AI Systems"
    p2.font.size = Pt(22)
    p2.font.color.rgb = RGBColor(148, 163, 184)
    p2.alignment = PP_ALIGN.CENTER

    # Footer
    txBox3 = slide.shapes.add_textbox(Inches(1), Inches(5.5), Inches(8), Inches(0.5))
    tf3 = txBox3.text_frame
    p3 = tf3.paragraphs[0]
    p3.text = "Powered by CrewAI + Ollama (Llama) | Zero API Cost Demo"
    p3.font.size = Pt(14)
    p3.font.color.rgb = RGBColor(100, 116, 139)
    p3.alignment = PP_ALIGN.CENTER


def add_agenda_slide(prs):
    """Slide 2: Agenda."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, 241, 245, 249)

    # Title
    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = "📋 Agenda"
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = RGBColor(15, 23, 42)

    items = [
        "1. What is Agentic AI?",
        "2. Agentic AI vs Traditional AI vs GenAI",
        "3. Core Concepts & Architecture",
        "4. Key Frameworks (CrewAI, LangGraph, AutoGen)",
        "5. Live Demo: Multi-Agent LinkedIn Content Writer",
        "6. Pydantic for Structured Outputs",
        "7. Enterprise Use Cases",
        "8. Future of Agentic AI",
    ]

    txBox2 = slide.shapes.add_textbox(Inches(1), Inches(1.3), Inches(8), Inches(5))
    tf2 = txBox2.text_frame
    tf2.word_wrap = True
    for item in items:
        p = tf2.add_paragraph()
        p.text = item
        p.font.size = Pt(20)
        p.font.color.rgb = RGBColor(30, 41, 59)
        p.space_after = Pt(12)


def add_what_is_agentic_ai(prs):
    """Slide 3: What is Agentic AI?"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, 255, 255, 255)

    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = "🧠 What is Agentic AI?"
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = RGBColor(15, 23, 42)

    content = [
        ("Definition:", "AI systems that can autonomously plan, reason, decide, and act to achieve goals — often collaborating with other agents."),
        ("Key Difference:", "Unlike chatbots that respond to one prompt, agents can break down complex tasks, use tools, iterate, and self-correct."),
        ("Analogy:", "Think of it as hiring a team of specialists who coordinate amongst themselves, rather than asking one person one question."),
    ]

    txBox2 = slide.shapes.add_textbox(Inches(0.5), Inches(1.4), Inches(9), Inches(5))
    tf2 = txBox2.text_frame
    tf2.word_wrap = True
    for label, desc in content:
        p = tf2.add_paragraph()
        run = p.add_run()
        run.text = f"{label} "
        run.font.bold = True
        run.font.size = Pt(18)
        run.font.color.rgb = RGBColor(37, 99, 235)
        run2 = p.add_run()
        run2.text = desc
        run2.font.size = Pt(18)
        run2.font.color.rgb = RGBColor(30, 41, 59)
        p.space_after = Pt(20)


def add_comparison_slide(prs):
    """Slide 4: Agentic AI vs Traditional AI vs GenAI."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, 248, 250, 252)

    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = "⚡ Agentic AI vs Traditional AI vs GenAI"
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = RGBColor(15, 23, 42)

    # Table-like comparison
    headers = ["", "Traditional AI", "Generative AI", "Agentic AI"]
    rows = [
        ["Approach", "Rules / ML models", "Prompt → Response", "Goal → Plan → Act"],
        ["Autonomy", "None", "Single turn", "Multi-step, self-directed"],
        ["Tools", "Hardcoded", "None", "Dynamic tool selection"],
        ["Iteration", "No", "No", "Yes — self-corrects"],
        ["Collaboration", "No", "No", "Multi-agent teamwork"],
        ["Example", "Spam filter", "ChatGPT", "CrewAI research crew"],
    ]

    top = Inches(1.3)
    left = Inches(0.3)
    width = Inches(9.4)
    row_height = Inches(0.55)

    for row_idx, row in enumerate([headers] + rows):
        for col_idx, cell_text in enumerate(row):
            col_width = Inches(2.1) if col_idx > 0 else Inches(1.7)
            col_left = left + Inches(1.7) * (0 if col_idx == 0 else 1) + Inches(2.1) * max(0, col_idx - 1) if col_idx > 0 else left
            # Simplified positioning
            x = left + sum([Inches(1.8)] + [Inches(2.5)] * (col_idx - 1) for _ in range(0))

            # Use simple textbox grid
    txBox2 = slide.shapes.add_textbox(Inches(0.3), Inches(1.3), Inches(9.4), Inches(5.5))
    tf2 = txBox2.text_frame
    tf2.word_wrap = True

    for row_idx, row in enumerate([headers] + rows):
        p = tf2.add_paragraph()
        line = "  |  ".join(f"{cell:<18}" for cell in row)
        p.text = line
        p.font.size = Pt(13)
        p.font.color.rgb = RGBColor(15, 23, 42)
        if row_idx == 0:
            p.font.bold = True
            p.font.color.rgb = RGBColor(37, 99, 235)
        p.space_after = Pt(8)


def add_core_concepts(prs):
    """Slide 5: Core Concepts."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, 255, 255, 255)

    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = "🏗️ Core Concepts of Agentic AI"
    p.font.size = Pt(30)
    p.font.bold = True
    p.font.color.rgb = RGBColor(15, 23, 42)

    concepts = [
        ("🤖 Agents", "Autonomous entities with roles, goals, and reasoning capabilities"),
        ("📋 Tasks", "Specific assignments with descriptions and expected outputs"),
        ("🔧 Tools", "External capabilities agents can invoke (search, APIs, databases)"),
        ("🔄 Process", "Workflow orchestration — sequential, parallel, or hierarchical"),
        ("🧠 Memory", "Short/long-term context for learning across interactions"),
        ("🤝 Delegation", "Agents can assign sub-tasks to other agents"),
    ]

    txBox2 = slide.shapes.add_textbox(Inches(0.5), Inches(1.3), Inches(9), Inches(5.5))
    tf2 = txBox2.text_frame
    tf2.word_wrap = True
    for emoji_title, desc in concepts:
        p = tf2.add_paragraph()
        run = p.add_run()
        run.text = f"{emoji_title}: "
        run.font.bold = True
        run.font.size = Pt(18)
        run.font.color.rgb = RGBColor(15, 23, 42)
        run2 = p.add_run()
        run2.text = desc
        run2.font.size = Pt(16)
        run2.font.color.rgb = RGBColor(71, 85, 105)
        p.space_after = Pt(14)


def add_architecture_slide(prs):
    """Slide 6: Architecture diagram (text-based)."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, 15, 23, 42)

    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = "🔀 Multi-Agent Architecture"
    p.font.size = Pt(30)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)

    diagram = """
┌─────────────────────────────────────────────────────┐
│                 CREW (Orchestrator)                   │
│                Process: Sequential                    │
├─────────────────────────────────────────────────────┤
│                                                      │
│  ┌──────────────┐   ┌──────────────┐   ┌──────────┐│
│  │  Research     │──▶│  Writer      │──▶│ Reviewer ││
│  │  Agent        │   │  Agent       │   │ Agent    ││
│  │              │   │              │   │          ││
│  │  🔧 Tools    │   │  ✍️ Create   │   │ ✅ Polish││
│  │  📊 Facts    │   │  📝 Draft    │   │ 🎯 Final ││
│  └──────────────┘   └──────────────┘   └──────────┘│
│                                                      │
├─────────────────────────────────────────────────────┤
│  LLM: Ollama (llama3)    │    Output: LinkedInPost   │
└─────────────────────────────────────────────────────┘
"""

    txBox2 = slide.shapes.add_textbox(Inches(0.3), Inches(1.2), Inches(9.4), Inches(5.5))
    tf2 = txBox2.text_frame
    tf2.word_wrap = False
    p2 = tf2.paragraphs[0]
    p2.text = diagram
    p2.font.size = Pt(11)
    p2.font.color.rgb = RGBColor(56, 189, 248)
    p2.font.name = "Courier New"


def add_frameworks_slide(prs):
    """Slide 7: Key Frameworks."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, 255, 255, 255)

    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = "🛠️ Key Agentic AI Frameworks"
    p.font.size = Pt(30)
    p.font.bold = True
    p.font.color.rgb = RGBColor(15, 23, 42)

    frameworks = [
        ("CrewAI", "Role-based agents, sequential/hierarchical processes, tool integration. Best for structured multi-agent workflows."),
        ("LangGraph", "Graph-based state machines for agent flows. Fine-grained control over execution paths."),
        ("AutoGen (Microsoft)", "Conversational agents that collaborate through chat. Great for research and code generation."),
        ("LlamaIndex Agents", "Specialised for RAG workflows — query planning, retrieval, and synthesis."),
        ("OpenAI Swarm", "Lightweight handoff-based multi-agent pattern. Minimalist approach."),
    ]

    txBox2 = slide.shapes.add_textbox(Inches(0.5), Inches(1.3), Inches(9), Inches(5.5))
    tf2 = txBox2.text_frame
    tf2.word_wrap = True
    for name, desc in frameworks:
        p = tf2.add_paragraph()
        run = p.add_run()
        run.text = f"• {name}: "
        run.font.bold = True
        run.font.size = Pt(16)
        run.font.color.rgb = RGBColor(37, 99, 235)
        run2 = p.add_run()
        run2.text = desc
        run2.font.size = Pt(15)
        run2.font.color.rgb = RGBColor(51, 65, 85)
        p.space_after = Pt(12)


def add_demo_slide(prs):
    """Slide 8: Live Demo Overview."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, 240, 253, 244)

    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = "🚀 Demo: CrewAI LinkedIn Content Writer"
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = RGBColor(15, 23, 42)

    details = [
        "✅ 100% local — Ollama + Llama (no API keys, no cost)",
        "✅ 3 agents: Research → Writer → Reviewer",
        "✅ Sequential workflow with context passing",
        "✅ Pydantic models for config validation & structured output",
        "✅ Topic driven from config.yaml (no code changes)",
        "✅ Verbose mode shows agent reasoning in terminal",
        "",
        "Tech Stack:",
        "  • Python 3.12 + CrewAI framework",
        "  • Ollama (llama3) for local LLM inference",
        "  • Pydantic for validation & structured data",
        "  • PyYAML for configuration",
    ]

    txBox2 = slide.shapes.add_textbox(Inches(0.5), Inches(1.3), Inches(9), Inches(5.5))
    tf2 = txBox2.text_frame
    tf2.word_wrap = True
    for line in details:
        p = tf2.add_paragraph()
        p.text = line
        p.font.size = Pt(17)
        p.font.color.rgb = RGBColor(30, 41, 59)
        p.space_after = Pt(6)


def add_pydantic_slide(prs):
    """Slide 9: Pydantic Integration."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, 255, 255, 255)

    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = "📐 Pydantic for Structured AI Outputs"
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = RGBColor(15, 23, 42)

    content = [
        "Why Pydantic in Agentic AI?",
        "",
        "• Type Safety — Catch invalid agent outputs early",
        "• Validation — Ensure fields meet constraints (word count, hashtag count)",
        "• Schema as Contract — Models define what agents MUST return",
        "• Serialisation — Easy JSON ↔ Python object conversion",
        "• Self-Documenting — Schema IS the documentation",
        "",
        "In This Project:",
        "",
        "  AppConfig         → Validates config.yaml (topic length, no placeholders)",
        "  ResearchFindings  → Structures research (key_findings, statistics, sources)",
        "  LinkedInPost      → Validates final post (hook, body, CTA, hashtags)",
    ]

    txBox2 = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(5.5))
    tf2 = txBox2.text_frame
    tf2.word_wrap = True
    for line in content:
        p = tf2.add_paragraph()
        p.text = line
        p.font.size = Pt(16)
        p.font.color.rgb = RGBColor(30, 41, 59)
        if line.startswith("Why") or line.startswith("In This"):
            p.font.bold = True
            p.font.color.rgb = RGBColor(37, 99, 235)
            p.font.size = Pt(18)
        p.space_after = Pt(4)


def add_enterprise_slide(prs):
    """Slide 10: Enterprise Use Cases."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, 248, 250, 252)

    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = "🏢 Enterprise Use Cases"
    p.font.size = Pt(30)
    p.font.bold = True
    p.font.color.rgb = RGBColor(15, 23, 42)

    cases = [
        ("Customer Support", "Triage → Research → Respond → Escalate agents"),
        ("Code Review", "Analyse → Test → Security Check → Report agents"),
        ("Document Processing", "Extract → Validate → Summarise → Route agents"),
        ("Market Research", "Search → Analyse → Compare → Report agents"),
        ("Incident Response", "Detect → Diagnose → Remediate → Notify agents"),
        ("Content Pipeline", "Research → Write → Review → Publish agents"),
    ]

    txBox2 = slide.shapes.add_textbox(Inches(0.5), Inches(1.3), Inches(9), Inches(5.5))
    tf2 = txBox2.text_frame
    tf2.word_wrap = True
    for title, desc in cases:
        p = tf2.add_paragraph()
        run = p.add_run()
        run.text = f"• {title}: "
        run.font.bold = True
        run.font.size = Pt(17)
        run.font.color.rgb = RGBColor(15, 23, 42)
        run2 = p.add_run()
        run2.text = desc
        run2.font.size = Pt(16)
        run2.font.color.rgb = RGBColor(71, 85, 105)
        p.space_after = Pt(12)


def add_future_slide(prs):
    """Slide 11: Future of Agentic AI."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, 255, 255, 255)

    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = "🔮 Future of Agentic AI"
    p.font.size = Pt(30)
    p.font.bold = True
    p.font.color.rgb = RGBColor(15, 23, 42)

    trends = [
        "🧠  Longer memory & persistent learning across sessions",
        "🌐  Internet-native agents that browse, transact, and negotiate",
        "🔗  Agent-to-agent protocols (like APIs but for AI agents)",
        "🏛️  Governance frameworks for autonomous decision-making",
        "💼  Human-in-the-loop patterns for high-stakes decisions",
        "⚡  Specialised small models (SLMs) for fast, cheap agent tasks",
        "🔒  Enterprise guardrails — audit trails, explainability, compliance",
    ]

    txBox2 = slide.shapes.add_textbox(Inches(0.5), Inches(1.3), Inches(9), Inches(5.5))
    tf2 = txBox2.text_frame
    tf2.word_wrap = True
    for trend in trends:
        p = tf2.add_paragraph()
        p.text = trend
        p.font.size = Pt(18)
        p.font.color.rgb = RGBColor(30, 41, 59)
        p.space_after = Pt(14)


def add_thankyou_slide(prs):
    """Slide 12: Thank You."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, 15, 23, 42)

    txBox = slide.shapes.add_textbox(Inches(1), Inches(2.5), Inches(8), Inches(1.5))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = "Thank You! 🙏"
    p.font.size = Pt(44)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)
    p.alignment = PP_ALIGN.CENTER

    txBox2 = slide.shapes.add_textbox(Inches(1), Inches(4), Inches(8), Inches(1))
    tf2 = txBox2.text_frame
    p2 = tf2.paragraphs[0]
    p2.text = "Questions? Let's discuss!"
    p2.font.size = Pt(22)
    p2.font.color.rgb = RGBColor(148, 163, 184)
    p2.alignment = PP_ALIGN.CENTER

    txBox3 = slide.shapes.add_textbox(Inches(1), Inches(5.2), Inches(8), Inches(0.5))
    tf3 = txBox3.text_frame
    p3 = tf3.paragraphs[0]
    p3.text = "GitHub: CrewAI-ContentWriter | Built with CrewAI + Ollama + Pydantic"
    p3.font.size = Pt(12)
    p3.font.color.rgb = RGBColor(100, 116, 139)
    p3.alignment = PP_ALIGN.CENTER


def main():
    """Generate the full Agentic AI presentation."""
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)

    # Build all slides
    add_title_slide(prs)
    add_agenda_slide(prs)
    add_what_is_agentic_ai(prs)
    add_comparison_slide(prs)
    add_core_concepts(prs)
    add_architecture_slide(prs)
    add_frameworks_slide(prs)
    add_demo_slide(prs)
    add_pydantic_slide(prs)
    add_enterprise_slide(prs)
    add_future_slide(prs)
    add_thankyou_slide(prs)

    # Save
    output_path = "AgenticAI_Presentation.pptx"
    prs.save(output_path)
    print(f"\n✅ Presentation saved: {output_path}")
    print(f"📊 Total slides: {len(prs.slides)}")
    print(f"\nSlide order:")
    slide_titles = [
        "Title — Agentic AI",
        "Agenda",
        "What is Agentic AI?",
        "Agentic AI vs Traditional AI vs GenAI",
        "Core Concepts",
        "Multi-Agent Architecture",
        "Key Frameworks",
        "Demo: CrewAI LinkedIn Content Writer",
        "Pydantic for Structured Outputs",
        "Enterprise Use Cases",
        "Future of Agentic AI",
        "Thank You",
    ]
    for i, title in enumerate(slide_titles, 1):
        print(f"  {i:2}. {title}")


if __name__ == "__main__":
    main()
