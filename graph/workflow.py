from langgraph.graph import START, END, StateGraph
from state.study_state import StudyAssistent
from agents.explanation_agent import explanation_agent
from agents.question_agent import question_agent
from agents.quiz_agent import quiz_agent
def build_graph():
    # create graph
    builder = StateGraph(StudyAssistent)
    # register agent
    builder.add_node("question",question_agent)
    builder.add_node("teacher",explanation_agent)
    builder.add_node("quiz", quiz_agent)
    # graph
    builder.add_edge(START, "question")
    builder.add_edge("question", "teacher")
    builder.add_edge("teacher", "quiz")
    builder.add_edge("quiz", END)
    # compile graph
    return builder.compile()