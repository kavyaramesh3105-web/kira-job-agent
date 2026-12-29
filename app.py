import streamlit as st
from data.jobs import jobs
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
            st.info("Job Search Module Coming Soon...")

    with colB:
        if st.button("📄 Analyze Resume", use_container_width=True):
            st.info("Resume AI Module Coming Soon...")

# ----------------------------
# SEARCH PAGE
# ----------------------------
elif page == "🔍 Search Jobs":

    st.title("🔍 AI Job Search")

    st.write("Here are the latest opportunities for you.")

    for job in jobs:

        with st.container():

            st.subheader(job["role"])

            st.write("🏢 Company:", job["company"])
            st.write("📍 Location:", job["location"])
            st.write("💰 Salary:", job["salary"])
            st.write("🎯 Match:", f'{job["match"]}%')

            st.link_button("Apply", job["apply"])

            st.divider()
# ----------------------------
# RESUME PAGE
# ----------------------------
elif page == "📄 Resume Analyzer":

    st.title("📄 Resume Analyzer")

    uploaded = st.file_uploader(
        "Upload your Resume",
        type=["pdf", "docx"]
    )

    if uploaded:
        st.success("Resume Uploaded Successfully!")

# ----------------------------
# DASHBOARD
# ----------------------------
elif page == "📊 Dashboard":

    st.title("📊 Dashboard")

    st.metric("Overall Match Score", "91%")

    st.progress(91)

    st.write("Detailed analytics coming soon...")

# ----------------------------
# SETTINGS
# ----------------------------
elif page == "⚙ Settings":

    st.title("⚙ Settings")

    st.text_input("Your Name", value="Kavya")

    st.text_input("Preferred Role", value="Operations")

    st.button("Save Settings")
