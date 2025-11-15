from pydantic import BaseModel
from typing import List

class FollowupInput(BaseModel):
    themes: List[str]
    emotions: List[str]

class FollowupOutput(BaseModel):
    questions: List[str]

def suggest_followups(data: FollowupInput) -> FollowupOutput:
    """
    Suggest 4 follow-up questions based on themes and emotions (rule-based).
    """
    questions = [
        f"How did you feel regarding the themes: {', '.join(data.themes)}?",
        f"Which emotion among {', '.join(data.emotions)} was strongest?",
        "Were there any people, animals, or figures present?",
        "Did any part of the dream feel especially significant or vivid?"
    ]
    return FollowupOutput(questions=questions)




