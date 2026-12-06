
import streamlit as st
import json
import pandas as pd

from pathlib import Path
from agent_core import CollegeAgent


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="CampusAI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# 2. CUSTOM CSS STYLING
# ==========================================

st.markdown("""
<style>

.brand-header {
    background: linear-gradient(
        135deg, #142B4A, #2563EB
    );
    padding: 25px;
    border-radius: 15px;
    margin-bottom: 25px;
}

.brand-title {
    color: white;
    font-size: 36px;
    font-weight: 700;
}

.brand-subtitle {
    color: #DBEAFE;
    font-size: 16px;
}

.welcome-card {
    background-color: #EFF6FF;
    padding: 25px;
    border-radius: 12px;
    border-left: 5px solid #2563EB;
    margin-bottom: 20px;
}

.service-card {
    background-color: #F8FAFC;
    border: 1px solid #E2E8F0;
    padding: 22px;
    border-radius: 12px;
    margin-bottom: 15px;
    min-height: 150px;
}

.service-icon {
    font-size: 30px;
}

.service-title {
    font-size: 20px;
    font-weight: 600;
    color: #142B4A;
}

.service-description {
    color: #64748B;
    font-size: 14px;
}

[data-testid="stMetric"] {
    background-color: #F8FAFC;
    border: 1px solid #E2E8F0;
    padding: 18px;
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. INITIALIZE SESSION STATE
# ==========================================

if "agent" not in st.session_state:
    st.session_state.agent = CollegeAgent()

if "messages" not in st.session_state:
    st.session_state.messages = []

if "last_result" not in st.session_state:
    st.session_state.last_result = None

if "execution_history" not in st.session_state:
    st.session_state.execution_history = []


# ==========================================
# 4. LOAD ACTUAL EVALUATION REPORT
# ==========================================

def load_evaluation_report():

    report_path = (
        Path(__file__).resolve().parent
        / "evaluation_core_report.json"
    )

    try:

        with open(
            report_path,
            "r",
            encoding="utf-8"
        ) as file:

            return json.load(file)

    except (OSError, json.JSONDecodeError):

        return None


report = load_evaluation_report()


# ==========================================
# 5. APPLICATION BRANDING
# ==========================================

st.html("""
    <div class="brand-header">

        <div class="brand-title">
            🎓 CampusAI
        </div>

        <div class="brand-subtitle">
            Intelligent Student Assistance Platform | Version 1.0
        </div>

    </div>
""")

# ==========================================
# 6. SIDEBAR NAVIGATION
# ==========================================

with st.sidebar:

    st.title("🎓 CampusAI")

    st.caption("Student Workspace")

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "🏠 Home",
            "💬 AI Assistant",
            "📊 Agent Monitor",
            "📋 Evaluation Reports"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.subheader("🤖 AI Engine")

    st.write("**Model:** Qwen 2.5:1.5B")

    st.write("**Inference:** Local Ollama")

    st.write("**Backend:** Python")

    st.write("**Frontend:** Streamlit")

    st.write("**LLM API Charges:** $0")

    st.divider()

    st.caption("CampusAI | Version 1.0")

    st.caption("College Internship Project")


# ==========================================
# 7. REUSABLE SERVICE CARD
# ==========================================

def service_card(icon, title, description):

    st.html(f"""
        <div class="service-card">
            <div class="service-icon">{icon}</div>
            <div class="service-title">{title}</div>
            <div class="service-description">{description}</div>
        </div>
    """)



# ==========================================
# 8. HOME PAGE
# ==========================================

if page == "🏠 Home":

    st.html("""
        <div class="welcome-card">

            <h2>Welcome to CampusAI!</h2>

            <p>
                Your intelligent academic companion,
                powered by local artificial intelligence.
            </p>

        </div>
    """)

    st.subheader("Platform Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        if report:

            st.metric(
                "Tests Passed",
                f'{report["passed"]}/{report["total_tests"]}'
            )

        else:

            st.metric("Tests Passed", "N/A")

    with col2:

        if report:

            st.metric(
                "Pass Rate",
                f'{report["pass_rate"]:.0f}%'
            )

        else:

            st.metric("Pass Rate", "N/A")

    with col3:

        st.metric("LLM API Charges", "$0")

    with col4:

        st.metric(
            "AI Model",
            "Qwen 2.5"
        )

    st.divider()

    st.subheader("AI Platform Capabilities")

    col1, col2 = st.columns(2)

    with col1:

        service_card(
            "💬",
            "Intelligent AI Assistant",
            "Ask academic questions, retrieve course fees "
            "and calculate marks using natural language."
        )

        service_card(
            "🧠",
            "Context and Memory",
            "Maintain conversation context and remember "
            "student information within the session."
        )

    with col2:

        service_card(
            "📊",
            "AI Observability",
            "Monitor agent execution, tool selection, "
            "LLM calls, latency and errors."
        )

        service_card(
            "📋",
            "Agent Evaluation",
            "Analyze automated test results and validate "
            "expected versus actual agent behavior."
        )
    st.divider()

    st.info(
        "CampusAI is an educational demonstration "
        "using sample college data and local AI inference."
    )

    st.caption(
        "Powered by Python | Streamlit | Ollama | Qwen"
    )

# ==========================================
# 9. AI ASSISTANT PAGE
# ==========================================

elif page == "💬 AI Assistant":

    st.header("💬 AI Assistant")

    st.caption(
        "Ask about course fees, academic marks "
        "and general academic concepts."
    )

    # --------------------------------------
    # A. DISPLAY SESSION METRICS
    # --------------------------------------

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Memory Size",
            len(
                st.session_state.agent.conversation_history
            )
        )

    with col2:

        st.metric(
            "Total LLM Calls",
            st.session_state.agent.total_llm_calls
        )

    with col3:

        st.metric(
            "Conversation Turns",
            len(st.session_state.messages) // 2
        )


    # --------------------------------------
    # B. CLEAR CONVERSATION
    # --------------------------------------

    if st.button("Clear Conversation"):

        st.session_state.agent = CollegeAgent()

        st.session_state.messages = []

        st.session_state.last_result = None

        st.session_state.execution_history = []

        st.rerun()


    st.divider()


    # --------------------------------------
    # C. DISPLAY WELCOME MESSAGE
    # --------------------------------------

    if not st.session_state.messages:

        with st.chat_message("assistant"):

            st.write(
                "Hello! I am CampusAI, "
                "your academic AI assistant."
            )

            st.markdown("""
**You can ask me:**

- What are the MBA course fees?
- Calculate average of 80, 90, 70
- Explain artificial intelligence
- My name is Avila
- What is my name?
            """)


    # --------------------------------------
    # D. DISPLAY CONVERSATION HISTORY
    # --------------------------------------

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.write(message["content"])


    # --------------------------------------
    # E. ACCEPT STUDENT QUESTION
    # --------------------------------------

    question = st.chat_input(
        "Ask your CampusAI Assistant..."
    )


    # --------------------------------------
    # F. PROCESS STUDENT QUESTION
    # --------------------------------------

    if question and question.strip():

        question = question.strip()

        st.session_state.messages.append({

            "role": "user",

            "content": question

        })


        with st.chat_message("user"):

            st.write(question)


        with st.chat_message("assistant"):

            with st.spinner("CampusAI is thinking..."):

                result = (
                    st.session_state.agent.run(question)
                )

                answer = result["answer"]

            st.write(answer)


        # ----------------------------------
        # G. SAVE ASSISTANT RESPONSE
        # ----------------------------------

        st.session_state.messages.append({

            "role": "assistant",

            "content": answer

        })


        # ----------------------------------
        # H. SAVE EXECUTION TRACE
        # ----------------------------------

        st.session_state.last_result = result

        st.session_state.execution_history.append({

            "question": question,

            **result

        })


        st.rerun()


    # --------------------------------------
    # I. DISPLAY LATEST EXECUTION TRACE
    # --------------------------------------

    if st.session_state.last_result:

        result = st.session_state.last_result

        with st.expander(
            "🔍 Latest Agent Execution Trace"
        ):

            col1, col2, col3 = st.columns(3)

            with col1:

                st.metric(
                    "Execution Time",
                    f'{result["execution_time"]} sec'
                )

            with col2:

                st.metric(
                    "LLM Calls",
                    result["llm_calls"]
                )

            with col3:

                st.metric(
                    "Memory Size",
                    result["memory_size"]
                )


            st.divider()

            st.write(
                "**Intent Route:**",
                result["route"]
            )

            st.write(
                "**Selected Tool:**",
                result["tool"] or "None"
            )

            st.write(
                "**Tool Result:**",
                result["tool_result"]
            )

            st.write(
                "**Guardrail:**",
                result["guardrail"]
            )

            st.write(
                "**Last Intent:**",
                result["last_intent"]
            )


            if result["decision"] is not None:

                st.write("**LLM Decision:**")

                st.json(result["decision"])


            if result["error"]:

                st.error(result["error"])

            else:

                st.success(
                    "Request processed without runtime errors."
                )


            st.divider()

            st.write("**Complete Execution Data:**")

            st.json(result)

# ==========================================
# 10. AGENT MONITOR PAGE
# ==========================================

elif page == "📊 Agent Monitor":

    st.header("📊 Agent Monitor")

    st.caption(
        "Monitor AI agent execution, performance "
        "and reliability."
    )

    # A. RETRIEVE EXECUTION HISTORY

    history = st.session_state.get(
        "execution_history", []
    )

    if not history:

        st.info(
            "No execution data available. "
            "Please ask questions in the AI Assistant."
        )

    else:

        # B. CONVERT LIST INTO DATAFRAME

        df = pd.DataFrame(history)

        # C. CALCULATE METRICS

        total_requests = len(df)

        total_llm_calls = df["llm_calls"].sum()

        average_latency = df["execution_time"].mean()

        maximum_latency = df["execution_time"].max()

        runtime_errors = df["error"].notna().sum()

        zero_llm_requests = (
            df["llm_calls"] == 0
        ).sum()

        zero_llm_percentage = (
            zero_llm_requests / total_requests
        ) * 100

        # D. DISPLAY METRICS

        st.subheader("Performance Overview")

        col1, col2, col3 = st.columns(3)

        with col1:

            st.metric(
                "Total Requests",
                total_requests
            )

        with col2:

            st.metric(
                "Total LLM Calls",
                total_llm_calls
            )

        with col3:

            st.metric(
                "Runtime Errors",
                runtime_errors
            )

        col4, col5, col6 = st.columns(3)

        with col4:

            st.metric(
                "Average Latency",
                f"{average_latency:.2f} sec"
            )

        with col5:

            st.metric(
                "Maximum Latency",
                f"{maximum_latency:.2f} sec"
            )

        with col6:

            st.metric(
                "Zero-LLM Requests",
                f"{zero_llm_percentage:.2f}%"
            )

        st.divider()

        # E. INTENT ROUTING ANALYSIS

        st.subheader("Intent Routing Distribution")

        route_counts = df["route"].value_counts()

        st.bar_chart(route_counts)

        st.divider()

        # F. RESPONSE LATENCY ANALYSIS

        st.subheader("Response Latency")

        latency_data = df[
            ["execution_time"]
        ].copy()

        latency_data.index = range(
            1, len(latency_data) + 1
        )

        latency_data.index.name = "Request"

        st.line_chart(latency_data)

        st.divider()

        # G. TOOL SELECTION ANALYSIS

        st.subheader("Tool Selection Distribution")

        tool_counts = (
            df["tool"]
            .fillna("None")
            .value_counts()
        )

        st.bar_chart(tool_counts)

        st.divider()

        # H. EXECUTION HISTORY TABLE

        st.subheader("Execution History")

        display_columns = [

            "question",
            "route",
            "tool",
            "guardrail",
            "llm_calls",
            "execution_time",
            "error"

        ]

        st.dataframe(

            df[display_columns],

            width="stretch",

            hide_index=True

        )

        st.divider()

        # I. INDIVIDUAL EXECUTION TRACE

        st.subheader("Inspect Individual Request")

        selected_request = st.selectbox(

            "Select a request",

            options=list(range(len(history))),

            format_func=lambda i: (
                f"{i + 1}. "
                f"{history[i]['question']}"
            )

        )

        st.json(history[selected_request])

        st.divider()

        # J. EXPORT EXECUTION LOGS

        st.download_button(

            label="Download Execution Logs",

            data=json.dumps(
                history,
                indent=4,
                ensure_ascii=False
            ),

            file_name="campusai_execution_logs.json",

            mime="application/json"

        )

# ==========================================
# 11. EVALUATION REPORTS PAGE
# ==========================================

elif page == "📋 Evaluation Reports":

    st.header("📋 Evaluation Reports")

    st.caption(
        "Automated AI agent quality and reliability "
        "evaluation."
    )

    if not report:

        st.warning(
            "Evaluation report not found or unreadable."
        )

        st.code("python evaluate_core.py")

    else:

        # A. OVERALL EVALUATION METRICS

        st.subheader("Evaluation Overview")

        col1, col2, col3, col4 = st.columns(4)

        with col1:

            st.metric(
                "Total Tests",
                report["total_tests"]
            )

        with col2:

            st.metric(
                "Passed",
                report["passed"]
            )

        with col3:

            st.metric(
                "Failed",
                report["failed"]
            )

        with col4:

            st.metric(
                "Pass Rate",
                f'{report["pass_rate"]:.2f}%'
            )

        if report["failed"] == 0:

            st.success(
                "All predefined evaluation tests passed."
            )

        else:

            st.warning(
                "Some evaluation tests failed. "
                "Inspect the individual test results."
            )

        st.divider()

        # B. AGENT QUALITY METRICS

        st.subheader("Agent Quality Metrics")

        quality_metrics = {

            "Route Accuracy":
                report["route_accuracy"],

            "Tool Accuracy":
                report["tool_accuracy"],

            "Answer Check Pass Rate":
                report["answer_check_pass_rate"],

            "LLM Call Compliance":
                report["llm_call_compliance"],

            "Runtime Error Free Rate":
                report["runtime_error_free_rate"]

        }

        for metric, value in quality_metrics.items():

            st.write(
                f"**{metric}: {value:.2f}%**"
            )

            st.progress(value / 100)

        st.divider()

        # C. EVALUATION PERFORMANCE

        st.subheader("Evaluation Performance")

        col1, col2, col3 = st.columns(3)

        with col1:

            st.metric(
                "Total LLM Calls",
                report["total_llm_calls"]
            )

        with col2:

            st.metric(
                "Total Execution Time",
                f'{report["total_execution_time"]} sec'
            )

        with col3:

            st.metric(
                "Average Test Time",
                f'{report["average_time_per_test"]} sec'
            )

        st.divider()

        # D. INDIVIDUAL TEST RESULTS

        st.subheader("Test Case Results")

        test_results = report["test_results"]

        rows = []

        for test in test_results:

            rows.append({

                "Test ID": test["test_id"],

                "Category": test["category"],

                "Question": test["question"],

                "Status": test["status"],

                "Route Check": test["checks"]["route"],

                "Tool Check": test["checks"]["tool"],

                "Answer Check": test["checks"]["answer"],

                "LLM Call Check":
                    test["checks"]["llm_calls"],

                "Error Free":
                    test["checks"]["no_runtime_error"],

                "Latency (sec)":
                    test["actual"]["execution_time"]

            })

        evaluation_df = pd.DataFrame(rows)

        st.dataframe(

            evaluation_df,

            width="stretch",

            hide_index=True

        )

        st.divider()

        # E. TEST CASE LATENCY

        st.subheader("Test Case Latency")

        latency_df = evaluation_df.set_index(
            "Test ID"
        )[["Latency (sec)"]]

        st.bar_chart(latency_df)

        st.divider()

        # F. INSPECT INDIVIDUAL TEST CASE

        st.subheader("Inspect Individual Test Case")

        selected_test = st.selectbox(

            "Select a test case",

            options=list(range(len(test_results))),

            format_func=lambda i: (

                f"{test_results[i]['test_id']} - "

                f"{test_results[i]['category']}"

            )

        )

        test = test_results[selected_test]

        st.write("**Question:**", test["question"])

        if test["status"] == "PASS":

            st.success("Test Status: PASS")

        else:

            st.error("Test Status: FAIL")

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("Expected Behavior")

            st.json(test["expected"])

        with col2:

            st.subheader("Actual Behavior")

            st.json(test["actual"])

        st.subheader("Evaluation Checks")

        for check, passed in test["checks"].items():

            if passed:

                st.success(f"{check}: PASS")

            else:

                st.error(f"{check}: FAIL")

        st.divider()

        # G. DOWNLOAD EVALUATION REPORT

        st.download_button(

            label="Download Evaluation Report",

            data=json.dumps(

                report,

                indent=4,

                ensure_ascii=False

            ),

            file_name="campusai_evaluation_report.json",

            mime="application/json"

        )

        st.info(
            "These results represent the saved evaluation "
            "of our predefined test dataset. They do not "
            "guarantee correctness for every possible question."
        )

