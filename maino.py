from graph import graph

initial_state = {
    "resume_path": "Resume/Aditya.pdf",
    "job_path": """
AI Engineer
Company: Microsoft

Location: Bangalore

Requirements:
- Python
- SQL
- LangGraph
- LangChain

Experience:
1+ years

Education:
Bachelor's Degree
"""
}

result = graph.invoke(initial_state)

resume = result["resume_data"]
job = result["job_data"]
match = result["match_score"]

print("=" * 40)
print("        AI JOB COPILOT REPORT")
print("=" * 40)

print(f"\nCandidate : {resume.name}")
print(f"Company   : {job.Company}")
print(f"Role      : {job.Title}")

print(f"\nMatch Score : {match['score']}%")

print("\nMatched Skills")
for skill in match["matched_skills"]:
    print(f"✔ {skill}")

print("\nMissing Skills")
for skill in match["missing_skills"]:
    print(f"✘ {skill}")

print("\nRecommendations")
for rec in result["recommendations"]:
    print(f"• {rec}")

print("=" * 40)