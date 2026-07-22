from graph import graph

initial_state = {
    "resume_path": "Resume/Aditya.pdf",
    "job_path": """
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


}

result = graph.invoke(initial_state)

print(result)