    """Quiz Agent - generates simple quiz items from a prompt."""
class QuizAgent:
    def __init__(self):
        pass

    def generate_quiz(self, text: str):
        topic = text.replace('Generate quiz for', '').strip()
        return f"[Quiz for] {topic}\n1. What is ...?\n2. Explain ..."
