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

ar=[1,2,3,4,5,6,6,7]
x=list(map(a:a+1,ar))