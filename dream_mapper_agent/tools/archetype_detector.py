
from pydantic import BaseModel
from typing import List

class ArchetypeInput(BaseModel):
    themes: List[str]
    emotions: List[str]

class ArchetypeOutput(BaseModel):
    archetypes: List[str]
    explanation: str


def detect_archetypes(data: dict) -> dict:
    """
    Detect dream archetypes from themes and emotions.
    Compatible with ADK automatic function calling.
    
    Input:
        data: dict with keys:
            - "themes": list of strings
            - "emotions": list of strings
    Output:
        dict with keys:
            - "archetypes": list of strings
            - "explanation": string
    """
    themes = data.get("themes", [])
    emotions = data.get("emotions", [])

    archetypes = []

    
    if any(t in ["running", "escape", "chase"] for t in themes):
        archetypes.append("Hero / Seeker")
    if any(t in ["forest", "nature"] for t in themes):
        archetypes.append("Shadow / Unknown")
    if any(t in ["light", "guidance"] for t in themes):
        archetypes.append("Guide / Wise Presence")

    explanation = "Archetypes derived from dream themes and emotions using simple rules."

    return {
        "archetypes": archetypes,
        "explanation": explanation
    }
