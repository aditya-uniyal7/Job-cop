def reconode(state):

    score = state["match_score"]["score"]

    if score >= 70:
        return {
            "recommendations": [
                "You are a good fit for this job!"
            ]
        }

    return {
        "recommendations": [
            "You may not be a good fit for this job."
        ]
    }