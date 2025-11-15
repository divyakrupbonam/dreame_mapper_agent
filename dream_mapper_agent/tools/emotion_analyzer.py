from pydantic import BaseModel
from typing import Dict, List

class EmotionInput(BaseModel):
    emotions: List[str]
    text: str  # full dream text (for heuristics)

class EmotionOutput(BaseModel):
    intensities: Dict[str, int]  # 1-5

def analyze_emotion(data: EmotionInput) -> EmotionOutput:
    """Return intensity 1-5 for each emotion using simple heuristics (count occurrences + modifiers)."""
    text = data.text.lower()
    intensities = {}
    for e in data.emotions:
        score = 1
        # seed
        if e in ["fear", "panic", "terrified"]:
            score = 3
        if e in ["joy", "hope", "calm"]:
            score = 2

        # modifiers by words in text
        if any(w in text for w in ["very", "extremely", "terribly", "overwhelming"]):
            score = min(5, score + 1)
        if any(w in text for w in ["slightly", "a little", "somewhat"]):
            score = max(1, score - 1)

        # boost if emotion word appears multiple times
        count = text.count(e)
        score = min(5, score + count - 1)

        intensities[e] = max(1, score)
    return EmotionOutput(intensities=intensities)
