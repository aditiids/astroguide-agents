from graph.state import AstroState
from backend.notification_agent import run_notification_agent


def planner_node(state: AstroState):
    skill_level = state.get("skill_level")

    if skill_level == "beginner":
        events = [
            {"time": "20:00", "object": "Moon"},
            {"time": "20:30", "object": "Jupiter"},
        ]
    elif skill_level == "intermediate":
        events = [
            {"time": "20:00", "object": "Moon"},
            {"time": "20:30", "object": "Jupiter"},
            {"time": "21:00", "object": "Mars"},
        ]
    else:
        events = [
            {"time": "20:00", "object": "Moon"},
        ]

    state["events"] = events
    print("[Planner] Generated events:", events)

    return state


def notification_node(state: AstroState):
    events = state.get("events", [])
    results = run_notification_agent(events)

    state["notification_results"] = results
    print("[Notification Node] Results:", results)

    return state
