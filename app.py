import streamlit as st
from datetime import datetime

from graph.graph_builder import graph


st.set_page_config(page_title="AstroGuide Agents")

st.title("AstroGuide Agents")
st.write("Generate a simple observation plan for tonight's sky.")

location = st.text_input("Location", value="Pune")
skill_level = st.selectbox(
    "Skill Level",
    ["beginner", "intermediate"],
)

if st.button("Generate Observation Plan"):
    initial_state = {
        "location": location,
        "skill_level": skill_level,
    }

    result = graph.invoke(initial_state)
    events = result.get("events", [])
    notification_results = result.get("notification_results", [])
    final_plan = result.get("final_plan")

    st.subheader("Agent Workflow")
    if events:
        st.success("Planner: Generated observation events")
    else:
        st.error("Planner failed")

    scheduled_notifications = [
        item for item in notification_results
        if item.get("status") == "scheduled"
    ]
    failed_notifications = [
        item for item in notification_results
        if item.get("status") == "failed"
    ]

    if scheduled_notifications:
        st.success("Notification Agent: Scheduled notifications")
    elif notification_results and len(failed_notifications) == len(notification_results):
        st.error("Notification Agent failed")
    else:
        st.warning("Notification Agent: Partial or unclear results")

    if final_plan:
        st.success("Teacher Agent: Created final plan")
    else:
        st.error("Teacher Agent failed")

    st.subheader("Events")
    if events:
        for event in events:
            st.write(f"- {event.get('object')} at {event.get('time')}")
    else:
        st.write("No events available.")

    st.subheader("Notification Results")
    valid_notify_times = []

    if notification_results:
        for item in notification_results:
            if item.get("status") == "scheduled":
                notify_time = item.get("notify_time")

                if isinstance(notify_time, datetime):
                    notify_time_text = notify_time.strftime("%H:%M")
                    valid_notify_times.append(notify_time)
                else:
                    notify_time_text = "Unknown"

                st.write(
                    f"- {item.get('object')}: scheduled "
                    f"at {notify_time_text} "
                    f"(Job ID: {item.get('job_id', 'N/A')})"
                )
            else:
                st.write(
                    f"- {item.get('object', 'Unknown')}: failed "
                    f"({item.get('reason', 'unknown_error')})"
                )
    else:
        st.write("No notification results available.")

    st.subheader("Next Event")
    if valid_notify_times:
        next_notify_time = min(valid_notify_times)
        st.write(
            f"Next notification at {next_notify_time.strftime('%H:%M')}"
        )
    else:
        st.write("No upcoming notifications available.")

    st.subheader("Final Plan")
    st.success(final_plan or "No final plan available.")
