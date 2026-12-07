from config.llm import llm
from state.study_state import StudyAssistent
def quiz_agent(state:StudyAssistent):
    prompt = f"""
    You are an educational quiz generator.

    Generate exactly 3 MCQs based on this explanation.

    Explanation:
    {state['explanation']}

    Requirements:
    1. Each question must have 4 options (A, B, C, D).
    2. Only one option should be correct.
    3. Mention the correct answer.
    4. Keep questions beginner-friendly.
    5. Do not generate questions outside the explanation.

    """
    response = llm.invoke(prompt)
    return {
        "quiz":response.content
    }