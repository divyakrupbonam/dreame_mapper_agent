from google.adk.agents.llm_agent import Agent
from dream_mapper_agent.tools.dream_logger import log_dream, list_dreams
from dream_mapper_agent.tools.theme_analyzer import analyze_dream
from dream_mapper_agent.tools.emotion_analyzer import analyze_emotion
from dream_mapper_agent.tools.archetype_detector import detect_archetypes
from dream_mapper_agent.tools.pattern_summarizer import summarize_patterns_tool
from dream_mapper_agent.tools.interpretation_helper import provide_insights
from dream_mapper_agent.tools.followup import suggest_followups
from dream_mapper_agent.tools.visualizer import generate_visuals

root_agent = Agent(
    model="gemini-2.5-flash",
    name="dream_mapper",
    description=(
        "AI Dream Mapper that logs dreams, analyzes patterns, detects "
        "archetypes, and generates insights and follow-ups."
    ),
    tools=[
        log_dream,
        list_dreams,
        analyze_dream,
        analyze_emotion,
        detect_archetypes,
        summarize_patterns_tool,  # use the wrapped tool
        generate_visuals,
        suggest_followups,
        provide_insights,
    ],
)
