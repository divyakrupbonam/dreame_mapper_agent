from pydantic import BaseModel

class DreamAnalysisInput(BaseModel):
    dream_text: str

class DreamAnalysisOutput(BaseModel):
    themes: list[str]
    emotions: list[str]

def analyze_dream(dream: DreamAnalysisInput) -> DreamAnalysisOutput:
    """Simple rule-based extraction of themes and emotions."""
    text = dream.dream_text.lower()
    themes, emotions = [], []

    if any(w in text for w in ["run", "chase", "escape"]):
        themes += ["running", "escape"]
    if any(w in text for w in ["forest", "woods", "trees"]):
        themes += ["forest", "nature"]
    if any(w in text for w in ["fly", "fall", "sky"]):
        themes += ["flight", "height"]
    if any(w in text for w in ["water", "river", "sea"]):
        themes += ["water"]
    if any(w in text for w in ["happy", "joy"]):
        emotions += ["joy"]
    if any(w in text for w in ["sad", "cry", "tears"]):
        emotions += ["sadness"]
    if any(w in text for w in ["fear", "scared", "panic"]):
        emotions += ["fear"]

    # Snake detection
    if any(w in text for w in ["snake", "snakes", "serpent"]):
        themes += ["snake", "danger", "reptile"]   # categorize the snake as a theme
        emotions += ["fear"]                       # optional: associate fear

    # deduplicate lists
    def unique(lst):
        seen = set()
        out = []
        for x in lst:
            if x not in seen:
                out.append(x)
                seen.add(x)
        return out

    return DreamAnalysisOutput(themes=unique(themes), emotions=unique(emotions))




