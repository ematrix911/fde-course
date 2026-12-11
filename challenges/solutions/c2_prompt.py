def build_prompt(question: str, tone: str) -> str:
    if not question.strip():
        raise ValueError("question is empty")
    return f"Answer in a {tone} tone.\nQuestion: {question.strip()}"
