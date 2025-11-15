    """Notes Agent - placeholder for summarization and flashcard generation."""
class NotesAgent:
    def __init__(self):
        pass

    def summarize(self, text: str) -> str:
        # Placeholder summary logic
        return "[Summary]\n" + text.replace('Summarize:', '').strip()

    def create_flashcards(self, text: str):
        # Placeholder: return list of Q/A tuples
        return [("What is X?", "X is ...")]
