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


def teacher_node(state: AstroState):
    events = state.get("events", [])
    notification_results = state.get("notification_results", [])

    if events:
        event_sentences = []

        for index, event in enumerate(events):
            event_time = event.get("time", "unknown time")
            object_name = event.get("object", "unknown object")

            if index == 0:
                event_sentences.append(
                    f"Tonight, start with the {object_name} at {event_time}."
                )
            else:
                event_sentences.append(
                    f"Then observe {object_name} at {event_time}."
                )

        explanation = " ".join(event_sentences)
    else:
        explanation = "No observation events are available tonight."

    if notification_results:
        explanation += " You will receive notifications before each event."

    state["final_plan"] = explanation
    print("[Teacher] Generated plan:", explanation)

    return state
