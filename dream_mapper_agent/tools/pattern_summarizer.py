from pydantic import BaseModel
from typing import List
from google.adk.tools import FunctionTool

# ---- Models ----
class DreamEntry(BaseModel):
    themes: List[str] = []
    emotions: List[str] = []

class PatternHistoryInput(BaseModel):
    history: List[DreamEntry]

# ---- Function ----
def summarize_patterns(data: PatternHistoryInput) -> dict:
    theme_counts, emotion_counts = {}, {}
    for entry in data.history:
        for t in entry.themes:
            theme_counts[t] = theme_counts.get(t, 0) + 1
        for e in entry.emotions:
            emotion_counts[e] = emotion_counts.get(e, 0) + 1

    top_themes = sorted(theme_counts.items(), key=lambda x: -x[1])[:6]
    top_emotions = sorted(emotion_counts.items(), key=lambda x: -x[1])[:6]

    return {
        "top_themes": top_themes,
        "top_emotions": top_emotions,
        "total_entries": len(data.history),
        "summary_text": (
            f"Most common themes: {', '.join([t for t,_ in top_themes])}. "
            f"Most common emotions: {', '.join([e for e,_ in top_emotions])}."
            if top_themes or top_emotions else "No patterns detected."
        ),
    }

# ---- Wrap in FunctionTool ----
summarize_patterns_tool = FunctionTool(func=summarize_patterns)
