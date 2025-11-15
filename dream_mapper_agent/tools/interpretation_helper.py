from pydantic import BaseModel
from typing import List, Dict

class DreamData(BaseModel):
    themes: List[str]
    emotions: List[str]
    archetypes: List[str] = []
    intensities: Dict[str, int] = {}

class InsightOutput(BaseModel):
    interpretation: str

def provide_insights(dream_data: DreamData) -> InsightOutput:
    """
    Simple symbolic interpretation without LLM.
    """
    themes = ", ".join(dream_data.themes) if dream_data.themes else "none"
    emotions = ", ".join(dream_data.emotions) if dream_data.emotions else "none"
    archetypes = ", ".join(dream_data.archetypes) if dream_data.archetypes else "none"

    interpretation = (
        f"This dream contains themes like {themes}, evokes emotions such as {emotions}, "
        f"and features archetypes: {archetypes}. "
        "Reflect on these elements to understand your inner experiences. "
        "Consider journaling or meditating briefly on key symbols."
    )

    return InsightOutput(interpretation=interpretation)






