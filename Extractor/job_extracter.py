from dotenv import load_dotenv
from langchain_groq import ChatGroq
from Schemas.job_schema import Jobdesc


llm=ChatGroq(

model="llama-3.3-70b-versatile",
temperature=0


)

jobstruct=llm.with_structured_output(Jobdesc)

def extract_jobs(job_text:str):
    
    result = jobstruct.invoke(
        f"""
Extract all important information from this Job Description.

Return:
- title
- company
- location
- required_skills
- preferred_skills
- experience
- education

Job Description:

{job_text}
"""





    )

    return result