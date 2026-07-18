from Extractor.resume_extract import extract_resume
from Extractor.job_extracter import extract_jobs
from Matcher.matcher import match_skills
resume = extract_resume("Resume/Aditya.pdf")

print(resume)

job_text = """
Backend Python Developer

Company: Microsoft

Location: Bangalore

Requirements:
- Python
- FastAPI
- Docker
- SQL
- Git
- LangChain

Experience:
2+ years

Education:
Bachelor's Degree
"""

job = extract_jobs(job_text)

print(job)




result = match_skills(resume, job)

print( result)