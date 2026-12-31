import os
import requests
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("RAPIDAPI_KEY")

if not API_KEY:
    API_KEY = st.secrets.get("RAPIDAPI_KEY", "")
st.write("API Key loaded:", bool(API_KEY))

def get_jobs():

    url = "https://jsearch.p.rapidapi.com/search-v2"

    querystring = {
        "query": "Operations Analyst Bangalore",
        "num_pages": "1",
        "country": "in",
        "date_posted": "all"
    }

    headers = {
        "x-rapidapi-key": API_KEY,
        "x-rapidapi-host": "jsearch.p.rapidapi.com"
    }

    response = requests.get(
        url,
        headers=headers,
        params=querystring
    )

    result = response.json()
    st.write("Status Code:", response.status_code)
    st.write(result)

    jobs = []

    # Make sure the response is successful
    if result.get("status") == "OK":

        # Get the list of jobs from the API response
        job_list = result.get("data", [])

        for job in job_list:

            jobs.append({
                "company": job.get("employer_name", "Unknown"),
                "role": job.get("job_title", "Unknown"),
                "location": job.get("job_city", "Unknown"),
                "salary": (
                  job.get("job_salary")
                  or job.get("job_salary_string")
                  or "Not Mentioned"
                ),
                "match": 90,
                "apply": job.get("job_apply_link", "#")
            })

    return jobs


if __name__ == "__main__":
    jobs = get_jobs()
    print(f"Found {len(jobs)} jobs")
    print(jobs[:3])   # Print first 3 jobs only