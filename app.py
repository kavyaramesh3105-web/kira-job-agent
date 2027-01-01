import streamlit as st
from data.jobs import get_jobs
from components.job_card import display_job_card

# ----------------------------
# Page Configuration
# ----------------------------
st.set_page_config(
    page_title="KIRA - AI Career Assistant",
    page_icon="🤖",
    layout="wide"
)

# ----------------------------
# Sidebar
# ----------------------------
st.sidebar.title("🤖 KIRA")
st.sidebar.markdown("### AI Career Assistant")

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home",
        "🔍 Search Jobs",
        "📄 Resume Analyzer",
        "📊 Dashboard",
        "⚙ Settings"
    ]
)

# ----------------------------
# HOME PAGE
# ----------------------------
if page == "🏠 Home":

    st.title("🤖 KIRA AI Career Assistant")

    st.subheader("Welcome, Kavya 👋")

    st.success("Your Personal AI Placement Assistant")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("## 🎯 Target Roles")
        st.checkbox("Operations", value=True)
        st.checkbox("Business Operations", value=True)
        st.checkbox("Supply Chain", value=True)
        st.checkbox("Procurement", value=True)
        st.checkbox("Business Analytics", value=True)

    with col2:
        st.markdown("## 📍 Preferred Locations")
        st.checkbox("Bangalore", value=True)
        st.checkbox("Hyderabad", value=True)
        st.checkbox("Chennai", value=True)
        st.checkbox("Pune", value=True)
        st.checkbox("Kochi", value=True)

    st.divider()

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Jobs Found Today", "42")
    c2.metric("High Match Jobs", "13")
    c3.metric("Applications", "0")
    c4.metric("Interviews", "0")

    st.divider()

    st.markdown("## 🚀 Quick Actions")

    colA, colB = st.columns(2)

    with colA:
        if st.button("🔍 Search Jobs", use_container_width=True):
            st.info("Use the Search Jobs page from the sidebar.")

    with colB:
        if st.button("📄 Analyze Resume", use_container_width=True):
            st.info("Resume Analyzer coming soon!")

# ----------------------------
# SEARCH JOBS PAGE
# ----------------------------
elif page == "🔍 Search Jobs":

    st.title("🔍 AI Job Search")

    role = st.text_input(
        "Job Role",
        value="Operations Analyst"
    )

    location = st.text_input(
        "Location",
        value="Bangalore"
    )

    col1, col2 = st.columns(2)

    with col1:

        experience = st.selectbox(
            "Experience",
            [
                "Any",
                "Fresher",
                "1-3 Years",
                "3-5 Years",
                "5+ Years"
            ]
        )

        work_mode = st.selectbox(
            "Work Mode",
            [
                "Any",
                "Remote",
                "Hybrid",
                "On-site"
            ]
        )

    with col2:

        salary_choice = st.selectbox(
            "Minimum Salary",
            [
                "Any",
                "3 LPA",
                "5 LPA",
                "8 LPA",
                "10 LPA",
                "15 LPA",
                "20 LPA"
            ]
        )

        salary_map = {
            "Any": 0,
            "3 LPA": 300000,
            "5 LPA": 500000,
            "8 LPA": 800000,
            "10 LPA": 1000000,
            "15 LPA": 1500000,
            "20 LPA": 2000000
        }

        min_salary = salary_map[salary_choice]

        num_jobs = st.slider(
            "Number of Jobs",
            min_value=10,
            max_value=50,
            value=20
        )

    search = st.button("🔍 Search Jobs")

    if search:

        with st.spinner("Searching jobs..."):

            jobs = get_jobs(
                role,
                location,
                experience,
                min_salary,
                work_mode,
                num_jobs
            )

        if len(jobs) == 0:
            st.warning("No jobs found.")

        else:

            st.success(f"Found {len(jobs)} jobs")

            for job in jobs:
                display_job_card(job)

# ----------------------------
# RESUME ANALYZER
# ----------------------------
elif page == "📄 Resume Analyzer":

    st.title("📄 Resume Analyzer")

    uploaded = st.file_uploader(
        "Upload your Resume",
        type=["pdf", "docx"]
    )

    if uploaded:
        st.success("Resume uploaded successfully!")

# ----------------------------
# DASHBOARD
# ----------------------------
elif page == "📊 Dashboard":

    st.title("📊 Dashboard")

    st.metric("Overall Match Score", "91%")

    st.progress(91)

    st.write("Analytics coming soon...")

# ----------------------------
# SETTINGS
# ----------------------------
elif page == "⚙ Settings":

    st.title("⚙ Settings")

    st.text_input("Your Name", value="Kavya")

    st.text_input("Preferred Role", value="Operations Analyst")

    st.button("Save Settings")