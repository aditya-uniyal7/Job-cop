from Extractor.resume_extract import extract_resume
def resume_node(state):
    resume=extract_resume(state["resume_path"])
    return {"resume_data": resume}
