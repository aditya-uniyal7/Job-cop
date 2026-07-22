from langgraph.graph import StateGraph
from state import State

from nodes.resumenode import resume_node
from nodes.jobnode import jobnode
from nodes.matchernode import matcher
from nodes.reconode import reconode

builder = StateGraph(State)

builder.add_node("resume", resume_node)
builder.add_node("job", jobnode)
builder.add_node("matcher", matcher)
builder.add_node("reco", reconode)

builder.set_entry_point("resume")
builder.add_edge("resume","job")
builder.add_edge("job","matcher")
builder.add_edge("matcher","reco")

builder.set_finish_point("reco")


graph = builder.compile()