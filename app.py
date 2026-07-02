from typing import TypedDict
from langgraph.graph import StateGraph,START,END
import random

class State(TypedDict):
    make_guess:int


def guess(state:State):
    guess = random.randint(1,100)
    return{"make_guess":guess}


def router(state:State):
    if state["make_guess"] < 50:
        return "Low"
    elif state["make_guess"] == 50:
        return "Mid"
    else:
        return "High"

def low(state: State):
    return {"make_guess": state["make_guess"]}

def mid(state: State):
    return {"make_guess": state["make_guess"]}

def high(state: State):
    return {"make_guess": state["make_guess"]}

builder = StateGraph(State)

builder.add_node("guess",guess)

builder.add_node("Low", low)
builder.add_node("Mid", mid)
builder.add_node("High", high)

builder.add_edge(START,"guess")

builder.add_edge("Low", END)
builder.add_edge("Mid", END)
builder.add_edge("High", END)

builder.add_conditional_edges("guess",router,{
    "Low" : "Low",
    "Mid":"Mid",
    "High":"High"
})
#WOWWWWW
graph = builder.compile()

for step in graph.stream({"make_guess":0}):
    print(step)
