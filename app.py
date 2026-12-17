
import streamlit as st
from datetime import date

from database import (
    initialize_database,
    add_follow_up,
    get_all_follow_ups,
    update_follow_up_status,
    save_customer_record,
    get_all_customers,
    search_customers,
    get_customer_records
)

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="RecallIQ | AI Business Memory",
    page_icon="🧠",
    layout="wide"
)

initialize_database()


# ---------------- CUSTOM STYLE ----------------

st.markdown("""
<style>
.main-title {
    font-size: 38px;
    font-weight: 800;
    margin-bottom: 0;
}

.subtitle {
    color: #9CA3AF;
    font-size: 16px;
    margin-top: 5px;
}

div[data-testid="stMetric"] {
    background: rgba(100, 116, 139, 0.10);
    padding: 18px;
    border-radius: 12px;
    border: 1px solid rgba(148, 163, 184, 0.2);
}

.footer {
    color: #9CA3AF;
    text-align: center;
    padding: 20px;
}
</style>
""", unsafe_allow_html=True)


# ---------------- HELPER FUNCTIONS ----------------

def load_follow_ups():
    try:
        return get_all_follow_ups()
    except Exception as error:
        st.error(f"Could not load follow-ups: {error}")
        return []


def get_dashboard_stats(follow_ups):

    today = date.today()

    pending = [
        task for task in follow_ups
        if task[4] == "Pending"
    ]

    completed = [
        task for task in follow_ups
        if task[4] == "Completed"
    ]

    overdue = [
        task for task in pending
        if date.fromisoformat(task[3]) < today
    ]

    due_today = [
        task for task in pending
        if date.fromisoformat(task[3]) == today
    ]

    upcoming = [
        task for task in pending
        if date.fromisoformat(task[3]) > today
    ]

    return {
        "total": len(follow_ups),
        "pending": len(pending),
        "completed": len(completed),
        "overdue": len(overdue),
        "due_today": len(due_today),
        "upcoming": len(upcoming)
    }


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.title("🧠 RecallIQ")
    st.caption("AI Business Memory Assistant")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "📊 Dashboard",
            "👥 Customer Memory",
            "🔎 Customer Profiles",
            "💬 Ask RecallIQ"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    sidebar_tasks = load_follow_ups()
    sidebar_stats = get_dashboard_stats(sidebar_tasks)

    st.caption("YOUR BUSINESS OVERVIEW")

    st.metric(
        "Total Follow-ups",
        sidebar_stats["total"]
    )

    st.metric(
        "Pending Tasks",
        sidebar_stats["pending"]
    )

    st.metric(
        "Due Today",
        sidebar_stats["due_today"]
    )

    st.divider()

    st.caption("Powered by Hindsight + Groq AI")


# ---------------- PAGE HEADER ----------------

st.markdown(
    '<p class="main-title">🧠 RecallIQ</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">Your intelligent AI business memory assistant</p>',
    unsafe_allow_html=True
)

st.divider()


# ==================================================
# PAGE 1: DASHBOARD
# ==================================================

if page == "📊 Dashboard":

    st.header("📊 Business Dashboard")

    st.write(
        "Monitor customer follow-ups and important business activities."
    )

    follow_ups = load_follow_ups()
    stats = get_dashboard_stats(follow_ups)

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Follow-ups", stats["total"])
    col2.metric("Pending", stats["pending"])
    col3.metric("Completed", stats["completed"])
    col4.metric("Overdue", stats["overdue"])

    st.caption(
        f"📅 Due today: {stats['due_today']} | "
        f"🔜 Upcoming: {stats['upcoming']}"
    )

    st.divider()

    st.subheader("📋 Customer Follow-up Tasks")

    if follow_ups:

        for task in follow_ups:

            task_id, name, details, due_date, status = task

            due = date.fromisoformat(due_date)
            today = date.today()

            with st.container(border=True):

                col1, col2 = st.columns([3, 1])

                with col1:

                    st.markdown(f"### 👤 {name}")
                    st.write(details)
                    st.caption(f"📅 Due date: {due_date}")

                    if status == "Completed":
                        st.success("Completed ✅")

                    elif due < today:
                        st.error("Overdue ⚠️")

                    elif due == today:
                        st.warning("Due today")

                    else:
                        st.info("Upcoming")

                with col2:

                    if status == "Pending":

                        if st.button(
                            "Mark Completed",
                            key=f"complete_{task_id}",
                            use_container_width=True
                        ):

                            update_follow_up_status(
                                task_id,
                                "Completed"
                            )

                            st.rerun()

    else:
        st.info("No follow-up tasks available yet.")


# ==================================================
# PAGE 2: CUSTOMER MEMORY
# ==================================================

elif page == "👥 Customer Memory":

    st.header("👥 Customer Memory")

    st.write(
        "Save customer preferences, conversations, "
        "purchase history and business information."
    )

    with st.form("customer_memory_form"):

        customer_name = st.text_input(
            "Customer Name",
            placeholder="Example: Priya"
        )

        interaction_type = st.selectbox(
            "Information Category",
            [
                "Customer Preference",
                "Purchase History",
                "Sales Conversation",
                "Follow-up",
                "Business Decision"
            ]
        )

        follow_up_date = None

        if interaction_type == "Follow-up":

            follow_up_date = st.date_input(
                "📅 Follow-up Date",
                value=date.today(),
                min_value=date.today()
            )

        customer_info = st.text_area(
            "Customer Conversation / Details",
            placeholder=(
                "Example: Priya prefers Samsung smartphones "
                "with 8GB RAM and a budget of ₹25,000."
            ),
            height=150
        )

        submitted = st.form_submit_button(
            "💾 Save Customer Memory",
            use_container_width=True
        )

    if submitted:

        if not customer_name.strip() or not customer_info.strip():

            st.warning("Please enter customer name and details.")

        else:

            try:

                from memory import store_memory

                memory_content = (
                    f"Customer: {customer_name}. "
                    f"Category: {interaction_type}. "
                    f"Details: {customer_info}."
                )

                if follow_up_date:
                    memory_content += (
                        f" Follow-up date: {follow_up_date.isoformat()}."
                    )

                with st.spinner("Saving customer information..."):

                    # Save to Hindsight
                    store_memory(memory_content)

                    # Save customer interaction to SQLite
                    save_customer_record(
                        customer_name,
                        interaction_type,
                        customer_info
                    )

                    # Save follow-up task to SQLite
                    if interaction_type == "Follow-up":

                        add_follow_up(
                            customer_name,
                            customer_info,
                            follow_up_date.isoformat()
                        )

                st.success(
                    "Customer memory saved successfully! 🧠"
                )

            except Exception as error:

                st.error(f"Memory saving failed: {error}")


# ==================================================
# PAGE 3: CUSTOMER PROFILES
# ==================================================

elif page == "🔎 Customer Profiles":

    st.header("🔎 Customer Profiles")

    st.write(
        "Search customers and explore their saved interaction history."
    )

    search_name = st.text_input(
        "Search Customer",
        placeholder="Enter customer name, e.g. Priya"
    )

    if search_name.strip():
        customers = search_customers(search_name)
    else:
        customers = get_all_customers()

    st.divider()

    if customers:

        unique_names = list(dict.fromkeys(
            customer[1] for customer in customers
        ))

        st.metric(
            "Customer Records Found",
            len(customers)
        )

        selected_customer = st.selectbox(
            "Select Customer Profile",
            unique_names
        )

        st.subheader(f"👤 {selected_customer}")

        profile_records = get_customer_records(selected_customer)

        st.write(
            f"**Total saved interactions:** {len(profile_records)}"
        )

        for record in profile_records:

            record_id, name, category, details, created_at = record

            with st.container(border=True):

                st.markdown(f"**📌 {category}**")
                st.write(details)
                st.caption(f"Saved on: {created_at}")

    else:

        st.info(
            "No customer profiles found. Save a customer interaction first."
        )


# ==================================================
# PAGE 4: ASK RECALLIQ
# ==================================================

elif page == "💬 Ask RecallIQ":

    st.header("💬 Ask RecallIQ")

    st.write(
        "Ask questions about customers, preferences, "
        "purchase history and business decisions."
    )

    with st.form("ask_recalliq_form"):

        question = st.text_input(
            "Your Question",
            placeholder="Example: What smartphone does Priya prefer?"
        )

        ask_submitted = st.form_submit_button(
            "🚀 Ask RecallIQ",
            use_container_width=True
        )

    if ask_submitted:

        if question.strip():

            try:

                from memory import search_memories
                from ai_engine import get_ai_response

                with st.spinner(
                    "Searching memories and generating your answer..."
                ):

                    memories = search_memories(question)

                    answer = get_ai_response(
                        question,
                        memories
                    )

                st.subheader("🧠 RecallIQ's Answer")
                st.write(answer)

                with st.expander("🔍 View Retrieved Memories"):

                    if memories:

                        for memory in memories:
                            st.write("•", memory)

                    else:
                        st.info("No relevant memories found.")

            except Exception as error:

                st.error(f"Something went wrong: {error}")

        else:

            st.warning("Please enter a question.")


# ---------------- FOOTER ----------------

st.divider()

st.markdown(
    '<p class="footer">RecallIQ | Powered by Hindsight Memory + Groq AI</p>',
    unsafe_allow_html=True
)
