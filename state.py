
from typing import TypedDict
from Schemas.schema import ResumeSkills

class State(TypedDict):
    
    resume_path: str
    job_path: str

    resume_data: ResumeSkills
    job_data: dict   


    match_score: float

    recommendations: list