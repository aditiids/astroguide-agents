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
    skill_level = state.get("skill_level", "beginner")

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

    fallback_explanation = explanation

    try:
        import os
        from openai import OpenAI

        api_key = os.getenv("OPENAI_API_KEY")

        if api_key:
            client = OpenAI(api_key=api_key)

            prompt_lines = [
                f"Create a simple, friendly astronomy observation plan for a {skill_level}.",
                "Events:",
            ]

            for event in events:
                event_time = event.get("time", "unknown time")
                object_name = event.get("object", "unknown object")
                prompt_lines.append(f"- {object_name} at {event_time}")

            if notification_results:
                prompt_lines.append(
                    "Mention that notifications will arrive before each event."
                )

            prompt = "\n".join(prompt_lines)

            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
            )

            llm_explanation = response.choices[0].message.content

            if llm_explanation:
                explanation = llm_explanation.strip()
                print("[Teacher] Using LLM")
            else:
                explanation = fallback_explanation
                print("[Teacher] Using fallback")
        else:
            explanation = fallback_explanation
            print("[Teacher] Using fallback")
    except Exception:
        explanation = fallback_explanation
        print("[Teacher] Using fallback")

    state["final_plan"] = explanation

    return state
