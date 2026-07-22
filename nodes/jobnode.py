from Extractor.job_extracter import extract_jobs
from state import State

def jobnode(state):
    jobdata=extract_jobs(state["job_path"])
    return ({"job_data":jobdata})
    