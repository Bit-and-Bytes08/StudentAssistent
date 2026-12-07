from graph.workflow import build_graph


def main():

    print("\n===== AI STUDY ASSISTANT =====")

    # Build graph
    graph = build_graph()

    # Get student question
    user_question = input("\nWhat do you want to learn? ")

    # Initial state
    initial_state = {
        "user_question": user_question,
        "topic_analyze": "",
        "explanation": "",
        "quiz": ""
    }

    # Execute graph
    result = graph.invoke(initial_state)

    # Display results
    print("\n===== TOPIC ANALYSIS =====")
    print(result["topic_analyze"])

    print("\n===== TEACHER EXPLANATION =====")
    print(result["explanation"])

    print("\n===== PRACTICE QUIZ =====")
    print(result["quiz"])


if __name__ == "__main__":
    main()