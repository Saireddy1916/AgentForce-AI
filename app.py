import json
import time
import pandas as pd
import streamlit as st

from src.workflow import agentforce
from src.agents import analyze_business_data


# PAGE CONFIGURATION

st.set_page_config(
    page_title="AgentForce AI",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)


# PROFESSIONAL UI DESIGN

st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        135deg, #080c18, #111b35, #17112e
    );
    color: white;
}

[data-testid="stSidebar"] {
    background: #0c1224;
}

[data-testid="stMetric"] {
    background: linear-gradient(
        135deg, #172554, #312e81
    );
    border: 1px solid #6366f1;
    border-radius: 18px;
    padding: 22px;
}

[data-testid="stMetricValue"] {
    color: #67e8f9;
}

.stButton > button {
    background: linear-gradient(
        90deg, #7c3aed, #2563eb
    );
    color: white;
    border: none;
    border-radius: 12px;
    padding: 12px;
    font-weight: bold;
    width: 100%;
}

.stTextArea textarea {
    background: #131d35;
    color: white;
    border: 1px solid #6366f1;
    border-radius: 12px;
}

.hero {
    background: linear-gradient(
        120deg, #312e81, #1d4ed8, #7e22ce
    );
    padding: 35px;
    border-radius: 22px;
    margin-bottom: 25px;
    color: white;
}

.agent-card {
    background: #172036;
    padding: 18px;
    border-radius: 14px;
    border-left: 4px solid #22d3ee;
    margin-bottom: 12px;
}

</style>
""", unsafe_allow_html=True)


# LOAD BUSINESS DATA

@st.cache_data
def load_business_data():
    return json.loads(analyze_business_data())


data = load_business_data()


# SESSION STATE

if "result" not in st.session_state:
    st.session_state.result = None

if "elapsed" not in st.session_state:
    st.session_state.elapsed = 0


# SIDEBAR

with st.sidebar:

    st.title("⚡ AgentForce AI")

    st.caption("Autonomous Business Intelligence")

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "🏠 Overview",
            "🤖 AI Command Center",
            "📊 Business Analytics",
            "📦 Inventory Intelligence",
            "👥 Customer Intelligence",
            "⚙️ System Architecture"
        ]
    )

    st.divider()

    st.subheader("System Configuration")

    st.success("● Application Ready")

    st.write("**Architecture:** Multi-Agent AI")
    st.write("**Orchestration:** LangGraph")
    st.write("**Agents:** 5")
    st.write("**Maximum retries:** 3")

    st.divider()

    st.caption("AgentForce AI | Enterprise AI Portfolio")


# MAIN HEADER

st.markdown("""
<div class="hero">
    <h1>⚡ AgentForce AI</h1>
    <h3>Autonomous Multi-Agent Business Intelligence</h3>
    <p>
        Transform business data into intelligent insights,
        strategic decisions and actionable reports.
    </p>
</div>
""", unsafe_allow_html=True)


# OVERVIEW PAGE

if page == "🏠 Overview":

    st.subheader("Business Performance Overview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Total Revenue",
        f"₹{data['total_revenue']:,.0f}"
    )

    c2.metric(
        "Gross Profit",
        f"₹{data['gross_profit']:,.0f}"
    )

    c3.metric(
        "Completed Orders",
        data["completed_orders"]
    )

    c4.metric(
        "Total Customers",
        data["total_customers"]
    )

    st.divider()

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Low Stock Products",
        len(data["low_stock_products"])
    )

    c2.metric(
        "At-Risk Customers",
        len(data["at_risk_customers"])
    )

    c3.metric(
        "Customer Satisfaction",
        f"{data['average_satisfaction']:.1f}/5"
    )

    st.subheader("Intelligent Agent Network")

    agents = [
        ("🧠 Supervisor Agent", "Task understanding and assignment"),
        ("🔍 Research Agent", "Business data collection and analysis"),
        ("📋 Planning Agent", "Strategic business planning"),
        ("⚡ Execution Agent", "Intelligent report generation"),
        ("🛡️ Quality Agent", "Validation and automatic correction")
    ]

    for name, description in agents:

        st.markdown(
            f"""
            <div class="agent-card">
                <h4>{name}</h4>
                <p>{description}</p>
            </div>
            """,
            unsafe_allow_html=True
        )


# AI COMMAND CENTER

elif page == "🤖 AI Command Center":

    st.subheader("🤖 Autonomous AI Command Center")

    examples = [
        "Analyze complete business performance.",
        "Which products need immediate restocking?",
        "Identify at-risk customers and recommend actions.",
        "Analyze revenue and profitability by product.",
        "Create a strategy to improve business revenue.",
        "Generate a complete monthly business report."
    ]

    selected = st.selectbox(
        "Choose a sample business question",
        examples
    )

    question = st.text_area(
        "Enter your business request",
        value=selected,
        height=130
    )

    if st.button("⚡ Execute Multi-Agent Workflow"):

        if not question.strip():
            st.warning("Please enter a business question.")

        else:

            st.session_state.result = None

            result = {
                "question": question,
                "attempts": 0,
                "approved": False
            }

            start_time = time.time()

            agent_names = {
                "supervisor": "🧠 Supervisor Agent",
                "research": "🔍 Research Agent",
                "planning": "📋 Planning Agent",
                "execution": "⚡ Execution Agent",
                "quality": "🛡️ Quality Agent",
                "human_review": "👤 Human Review Required"
            }

            try:

                with st.status(
                    "Multi-agent workflow running...",
                    expanded=True
                ) as status:

                    for event in agentforce.stream(
                        result,
                        config={"recursion_limit": 30},
                        stream_mode="updates"
                    ):

                        for agent_name, update in event.items():

                            if isinstance(update, dict):
                                result.update(update)

                            st.write(
                                f"✅ {agent_names.get(agent_name, agent_name)}"
                                " — Step completed"
                            )

                            if agent_name == "quality":

                                if result.get("approved"):
                                    st.success("Report approved.")

                                else:
                                    st.warning(
                                        "Report rejected by Quality Agent."
                                    )

                    if result.get("approved"):

                        status.update(
                            label="Workflow completed successfully!",
                            state="complete"
                        )

                    else:

                        status.update(
                            label="Workflow finished — Human review required",
                            state="complete"
                        )

                st.session_state.result = result

                st.session_state.elapsed = (
                    time.time() - start_time
                )

            except Exception as error:

                st.error(
                    f"Workflow failed: {type(error).__name__}. "
                    "Check your Azure configuration, model "
                    "availability and terminal logs."
                )


    if st.session_state.result:

        result = st.session_state.result

        st.divider()

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Execution Attempts",
            result.get("attempts", 0)
        )

        c2.metric(
            "Execution Time",
            f"{st.session_state.elapsed:.1f}s"
        )

        c3.metric(
            "Quality Status",
            "Approved" if result.get("approved")
            else "Review Required"
        )

        if result.get("approved"):
            st.success("AI Quality Agent approved this report.")

        else:
            st.warning(
                "This report has not passed quality validation. "
                "Human review is required."
            )

        tabs = st.tabs([
            "📄 Final Report",
            "🧠 Supervisor",
            "🔍 Research",
            "📋 Planning",
            "🛡️ Quality"
        ])

        with tabs[0]:

            report = result.get("report", "")

            st.markdown(report)

            st.download_button(
                "⬇️ Download Business Report",
                data=(
                    report if result.get("approved")
                    else "UNAPPROVED DRAFT - HUMAN REVIEW REQUIRED\n\n"
                    + report
                ),
                file_name=(
                    "AgentForce_Business_Report.md"
                    if result.get("approved")
                    else "AgentForce_Unapproved_Draft.md"
                ),
                mime="text/markdown"
            )

        with tabs[1]:
            st.markdown(result.get("supervisor", ""))

        with tabs[2]:
            st.json(json.loads(result.get("research", "{}")))

        with tabs[3]:
            st.markdown(result.get("plan", ""))

        with tabs[4]:
            st.markdown(result.get("quality", ""))


# BUSINESS ANALYTICS

elif page == "📊 Business Analytics":

    st.subheader("📊 Business Analytics Dashboard")

    c1, c2 = st.columns(2)

    with c1:

        st.markdown("### Revenue by Product")

        product_df = pd.DataFrame(
            list(data["revenue_by_product"].items()),
            columns=["Product", "Revenue"]
        )

        st.bar_chart(
            product_df.set_index("Product"),
            color="#8b5cf6"
        )

    with c2:

        st.markdown("### Revenue by Region")

        region_df = pd.DataFrame(
            list(data["revenue_by_region"].items()),
            columns=["Region", "Revenue"]
        )

        st.bar_chart(
            region_df.set_index("Region"),
            color="#22d3ee"
        )

    st.markdown("### Gross Profit by Product")

    profit_df = pd.DataFrame(
        list(data["profit_by_product"].items()),
        columns=["Product", "Gross Profit"]
    )

    st.bar_chart(
        profit_df.set_index("Product"),
        color="#10b981"
    )

    st.dataframe(
        profit_df,
        use_container_width=True,
        hide_index=True
    )


# INVENTORY INTELLIGENCE

elif page == "📦 Inventory Intelligence":

    st.subheader("📦 Inventory Intelligence")

    low_stock = pd.DataFrame(data["low_stock_products"])

    if not low_stock.empty:

        st.warning(
            f"{len(low_stock)} products require restocking attention."
        )

        low_stock["stock_gap"] = (
            low_stock["reorder_level"]
            - low_stock["stock_quantity"]
        ).clip(lower=0)

        st.dataframe(
            low_stock,
            use_container_width=True,
            hide_index=True
        )

        st.bar_chart(
            low_stock.set_index("product_name")[
                ["stock_quantity", "reorder_level"]
            ]
        )

    else:

        st.success("All products have sufficient stock.")


# CUSTOMER INTELLIGENCE

elif page == "👥 Customer Intelligence":

    st.subheader("👥 Customer Intelligence")

    c1, c2 = st.columns(2)

    c1.metric(
        "Total Customers",
        data["total_customers"]
    )

    c2.metric(
        "Average Satisfaction",
        f"{data['average_satisfaction']:.1f}/5"
    )

    st.markdown("### Customers at Risk")

    st.dataframe(
        pd.DataFrame(data["at_risk_customers"]),
        use_container_width=True,
        hide_index=True
    )

    st.markdown("### High-Value Customers")

    st.dataframe(
        pd.DataFrame(data["top_customers"]),
        use_container_width=True,
        hide_index=True
    )

    st.markdown("### Customer Segments")

    segments = pd.DataFrame(
        list(data["customer_segments"].items()),
        columns=["Segment", "Customers"]
    )

    st.bar_chart(
        segments.set_index("Segment"),
        color="#a855f7"
    )


# SYSTEM ARCHITECTURE

elif page == "⚙️ System Architecture":

    st.subheader("⚙️ Multi-Agent System Architecture")

    st.graphviz_chart("""
    digraph AgentForce {

        rankdir=TB;
        bgcolor="transparent";

        node [
            shape=box,
            style="rounded,filled",
            fillcolor="#312e81",
            fontcolor="white",
            color="#818cf8"
        ];

        edge [color="#94a3b8", fontcolor="#e2e8f0"];

        User -> Supervisor;
        Supervisor -> Research;
        Research -> Planning;
        Planning -> Execution;
        Execution -> Quality;
        Quality -> Report [label="Approved"];
        Quality -> Planning [label="Retry"];
        Quality -> HumanReview [label="Max attempts"];

        Report [fillcolor="#047857"];
        HumanReview [fillcolor="#b45309"];

    }
    """)

    st.subheader("Technology Stack")

    st.table(pd.DataFrame({
        "Technology": [
            "Python",
            "LangGraph",
            "Azure OpenAI",
            "Pandas",
            "Pydantic",
            "Streamlit"
        ],
        "Purpose": [
            "Application development",
            "Multi-agent orchestration",
            "Agent intelligence",
            "Business analytics",
            "Structured output validation",
            "Interactive dashboard"
        ]
    }))
    