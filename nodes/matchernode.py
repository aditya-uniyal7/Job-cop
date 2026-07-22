from state import State


from Matcher.matcher import match_skills

def matcher(state):

    match_score = match_skills(
        state["resume_data"],
        state["job_data"]
    )

    return {
        "match_score": match_score
    }