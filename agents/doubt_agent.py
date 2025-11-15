    """Doubt Agent - placeholder for answering conceptual questions."""
class DoubtAgent:
    def __init__(self):
        pass

    def answer_question(self, text: str) -> str:
        q = text.replace('Explain', '').replace('explain', '').strip()
        return f"[Answer]\nThis is a placeholder answer for: {q}\nProvide step-by-step reasoning here."
