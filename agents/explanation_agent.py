from config.llm import llm
from state.study_state import StudyAssistent
def explanation_agent(state:StudyAssistent):
    prompt = f"""
    You are experienced programing teacher.
    explain the following topic:
    topic Analysics: {state["topic_analyze"]}
    question: {state["user_question"]}
     Requirements:
    1. Explain the concept.
    2. Explain important points.
    3. Give simple Python examples.
    4. Include practical use cases.

    Keep the explanation beginner-friendly."""
    response = llm.invoke(prompt)
    return {
        "explanation":response.content
    }