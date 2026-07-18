def match_skills(resume, job):

    # Resume skills -> set
    resume_skills = set(
        skill.lower() for skill in resume.skills
    )

    # Job required skills -> set
    job_skills = set(
        skill.lower() for skill in job.required_skills
    )

    # Common skills
    matched = list(resume_skills & job_skills)

    # Skills missing in resume
    missing = list(job_skills - resume_skills)

    # Match score
    score = round(
        (len(matched) / len(job_skills)) * 100,
        2
    )

    return {
        "score": score,
        "matched_skills": matched,
        "missing_skills": missing
    }