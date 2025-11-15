    """Router Agent - simple intent-based router for demo purposes."""
from typing import Any

class RouterAgent:
    def __init__(self):
        pass

    def route(self, text: str) -> str:
        text_lower = text.lower()
        if 'summarize' in text_lower or 'summary' in text_lower:
            from .notes_agent import NotesAgent
            agent = NotesAgent()
            return agent.summarize(text)
        if 'quiz' in text_lower or 'generate questions' in text_lower:
            from .quiz_agent import QuizAgent
            agent = QuizAgent()
            return agent.generate_quiz(text)
        if 'explain' in text_lower or 'what is' in text_lower:
            from .doubt_agent import DoubtAgent
            agent = DoubtAgent()
            return agent.answer_question(text)
        # default
        return "I'm not sure which agent to use. Try: Summarize, Quiz, or Explain."
