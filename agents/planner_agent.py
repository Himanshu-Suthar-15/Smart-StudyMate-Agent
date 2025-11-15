    """Study Planner Agent - generates a simple study plan given dates or topics."""
class PlannerAgent:
    def __init__(self):
        pass

    def create_plan(self, topics, days=7):
        schedule = {}
        for i, t in enumerate(topics[:days]):
            schedule[f'Day {i+1}'] = t
        return schedule
