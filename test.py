"""from typing import TypedDict
from langgraph.graph import StateGraph,START,END


class agent(TypedDict):
    message:str
    

def message(state:agent) ->agent:
    state["message"]="hey therre" + state["message"] + "oooo"
    return state

graph=StateGraph(agent)

graph.add_node("greeter",message)
graph.add_edge(START, "greeter")
graph.add_edge("greeter", END)

app=graph.compile()
result = app.invoke({"message": "John"})
print(result)"""

from typing import TypedDict
from langgraph.graph import StateGraph,START,END

class homework(TypedDict):
    message:str

def message(state:homework):
    state["message"]="r u  "+ state["message"]+"? , how are you?"
    return state
graph=StateGraph(homework)
graph.add_node("message",message)
graph.add_edge(START,"message")
graph.add_edge("message",END)

builder=graph.compile()
final=builder.invoke({"message":"ADITYA"})
print(final["message"])