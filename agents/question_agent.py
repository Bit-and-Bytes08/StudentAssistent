from config.llm import llm
from state.study_state import StudyAssistent

def question_agent(state:StudyAssistent):
    prompt = f"""
    You are question analyze agent.
    Analyze the student's question.
    Student Question: {state["user_question"]}
    Identify:
    1. Main topic
    2. Important concepts
    3. What the student needs to understand

    Keep your analysis short and simple. """
    response = llm.invoke(prompt)
    return {
        "topic_analyze":response.content
    }