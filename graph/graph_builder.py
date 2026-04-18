from langgraph.graph import StateGraph, END

from graph.state import AstroState
from graph.nodes import planner_node, notification_node, teacher_node


workflow = StateGraph(AstroState)

workflow.add_node("planner", planner_node)
workflow.add_node("notification", notification_node)
workflow.add_node("teacher", teacher_node)

workflow.set_entry_point("planner")

workflow.add_edge("planner", "notification")
workflow.add_edge("notification", "teacher")
workflow.add_edge("teacher", END)

graph = workflow.compile()


if __name__ == "__main__":
    initial_state = {
        "location": "Pune",
        "skill_level": "beginner",
    }

    result = graph.invoke(initial_state)

    print("\nFinal State:")
    print(result)
