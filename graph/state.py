from typing import TypedDict, List, Dict


class AstroState(TypedDict, total=False):
    location: str
    datetime: str
    skill_level: str

    events: List[Dict]
    notification_results: List[Dict]

    final_plan: str

    errors: List[str]