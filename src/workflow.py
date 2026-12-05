from langgraph.graph import StateGraph, START, END

from src.agents import (
    AgentState,
    supervisor_agent,
    research_agent,
    planning_agent,
    execution_agent,
    quality_agent
)


MAX_ATTEMPTS = 3


# Conditional decision-making

def quality_decision(state: AgentState):

    if state.get("approved", False):
        return "approved"

    if state.get("attempts", 0) >= MAX_ATTEMPTS:
        return "human_review"

    return "retry"


# Human review fallback

def human_review_agent(state: AgentState):

    return {
        "approved": False,
        "quality": (
            "Maximum retry attempts reached. "
            "Human review required.\n\n"
            + state.get("quality", "")
        )
    }


# Build the multi-agent workflow

def build_workflow():

    workflow = StateGraph(AgentState)

    # Register agents

    workflow.add_node("supervisor", supervisor_agent)
    workflow.add_node("research", research_agent)
    workflow.add_node("planning", planning_agent)
    workflow.add_node("execution", execution_agent)
    workflow.add_node("quality", quality_agent)
    workflow.add_node("human_review", human_review_agent)

    # Connect agents

    workflow.add_edge(START, "supervisor")
    workflow.add_edge("supervisor", "research")
    workflow.add_edge("research", "planning")
    workflow.add_edge("planning", "execution")
    workflow.add_edge("execution", "quality")

    # Conditional routing

    workflow.add_conditional_edges(
        "quality",
        quality_decision,
        {
            "approved": END,
            "retry": "planning",
            "human_review": "human_review"
        }
    )

    workflow.add_edge("human_review", END)

    return workflow.compile()


# Compile application

agentforce = build_workflow()


# Execute user requests

def run_agentforce(question: str):

    return agentforce.invoke(
        {
            "question": question,
            "attempts": 0,
            "approved": False
        },
        config={"recursion_limit": 30}
    )


# Test complete workflow

if __name__ == "__main__":

    question = (
        "Analyze November 2026 business performance. "
        "Identify revenue, gross profit, low-stock products, "
        "at-risk customers and recommend business improvements."
    )

    print("\nAgentForce AI Started...\n")

    result = run_agentforce(question)

    print("\n" + "=" * 60)
    print("SUPERVISOR AGENT")
    print("=" * 60)
    print(result["supervisor"])

    print("\n" + "=" * 60)
    print("RESEARCH AGENT")
    print("=" * 60)
    print(result["research"])

    print("\n" + "=" * 60)
    print("PLANNING AGENT")
    print("=" * 60)
    print(result["plan"])

    print("\n" + "=" * 60)
    print("EXECUTION AGENT - BUSINESS REPORT")
    print("=" * 60)
    print(result["report"])

    print("\n" + "=" * 60)
    print("QUALITY AGENT")
    print("=" * 60)
    print(result["quality"])

    print("\nApproved:", result["approved"])
    print("Total Attempts:", result["attempts"])

    if result["approved"]:
        print("\nWorkflow completed successfully.")
    else:
        print("\nReport requires human review.")