import os
import requests
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

# ----------------------------
# Load RapidAPI Key
# ----------------------------
API_KEY = os.getenv("RAPIDAPI_KEY")

if not API_KEY:
    API_KEY = st.secrets.get("RAPIDAPI_KEY", "")


# ----------------------------
# Get Jobs
# ----------------------------
def get_jobs(
    role,
    location,
    experience,
    min_salary,
    work_mode,
    num_jobs
):

    url = "https://jsearch.p.rapidapi.com/search-v2"

    querystring = {
        "query": f"{role} {location}",
        "num_pages": "1",
        "country": "in",
        "date_posted": "all"
    }

    headers = {
        "x-rapidapi-key": API_KEY,
        "x-rapidapi-host": "jsearch.p.rapidapi.com"
    }

    try:

        response = requests.get(
            url,
            headers=headers,
            params=querystring,
            timeout=20
        )

        response.raise_for_status()

    except requests.exceptions.RequestException as e:
        st.error(f"API Error: {e}")
        return []

    result = response.json()

    jobs = []

    if result.get("status") != "OK":
        return []

    job_list = result.get("data", {}).get("jobs", [])

    filtered_jobs = []

    for job in job_list:

        # ----------------------------
        # Salary Filter
        # ----------------------------
        salary = job.get("job_min_salary")

        # Only filter if salary exists
        if salary is not None:
            try:
                salary = int(salary)
                if salary < min_salary:
                    continue
            except:
                pass

        # ----------------------------
        # Experience Filter
        # ----------------------------
        if experience != "Any":

            description = (
                str(job.get("job_description", ""))
                + " "
                + str(job.get("job_highlights", ""))
            ).lower()

            if experience == "Fresher":
                keywords = [
                    "fresher",
                    "graduate",
                    "entry",
                    "0-1",
                    "0 year",
                    "campus"
                ]

                if not any(word in description for word in keywords):
                    continue

        # ----------------------------
        # Work Mode Filter
        # ----------------------------
        remote = job.get("job_is_remote")

        if work_mode == "Remote":
            if remote is False:
                continue

        # JSearch doesn't clearly distinguish
        # Hybrid / On-site, so we don't filter them.

        filtered_jobs.append(job)

    # Limit jobs
    filtered_jobs = filtered_jobs[:num_jobs]

    # ----------------------------
    # Convert to KIRA format
    # ----------------------------
    for job in filtered_jobs:

        salary = (
            job.get("job_salary")
            or job.get("job_salary_string")
            or "Not Mentioned"
        )

        jobs.append({

            "company": job.get(
                "employer_name",
                "Unknown Company"
            ),

            "role": job.get(
                "job_title",
                "Unknown Role"
            ),

            "location": job.get(
                "job_city",
                "Unknown"
            ),

            "salary": salary,

            "match": 90,

            "apply": (
                job.get("job_apply_link")
                or job.get("job_google_link")
                or "#"
            )
        })

    return jobs


# ----------------------------
# Test
# ----------------------------
if __name__ == "__main__":

    jobs = get_jobs(
        role="Operations Analyst",
        location="Bangalore",
        experience="Any",
        min_salary=0,
        work_mode="Any",
        num_jobs=10
    )

    print(f"Found {len(jobs)} jobs")

    for job in jobs[:3]:
        print(job)