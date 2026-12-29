import streamlit as st


def display_job_card(job):

    with st.container():

        st.markdown("---")

        col1, col2 = st.columns([4,1])

        with col1:
            st.subheader(job["role"])
            st.write(f"🏢 **{job['company']}**")
            st.write(f"📍 {job['location']}")
            st.write(f"💰 {job['salary']}")

        with col2:
            st.metric("Match", f"{job['match']}%")

        st.link_button("🚀 Apply Now", job["apply"])
