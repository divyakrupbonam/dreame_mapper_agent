from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List, Dict

class DreamLog(BaseModel):
    dream_text: str
    additional_notes: Optional[str] = None

# In-memory store
dream_memory: List[Dict] = []

def log_dream(dream: DreamLog) -> Dict:
    entry = {
        "id": len(dream_memory) + 1,
        "text": dream.dream_text,
        "notes": dream.additional_notes,
        "timestamp": datetime.utcnow().isoformat(),
    }
    dream_memory.append(entry)
    return {"status": "logged", "entry": entry}

def list_dreams() -> Dict:
    return {"count": len(dream_memory), "dreams": dream_memory}




