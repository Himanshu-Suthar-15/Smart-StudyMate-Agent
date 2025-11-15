  # Smart StudyMate Agent
  An AI-powered personal study companion that automates notes, solves doubts, generates quizzes, and builds personalized study plans.

  ## Overview
  Smart StudyMate Agent helps students learn efficiently by automating tasks such as summarizing notes, creating quizzes, answering questions, and creating study plans.

  ## Quickstart (local)
  1. Create a Python virtual environment
     ```bash
     python -m venv venv
     source venv/bin/activate   # on Windows: venv\Scripts\activate
     pip install -r requirements.txt
     ```
  2. Run the example CLI:
     ```bash
     python main.py --help
     ```

  ## Files included
  - `main.py` - minimal entrypoint / demonstration CLI
  - `agents/` - starter agent modules (router, notes, quiz, doubt, planner)
  - `configs/agent_engine_config.json` - sample Agent Engine config placeholder
  - `requirements.txt` - Python dependencies
  - `LICENSE` - CC-BY-SA 4.0 recommended for winners (see competition rules)

  ## Deployment & Notes (important)
  - **Deployment sentence for Kaggle submission** (add to your writeup):

"The agent can be deployed using Google Agent Engine; configuration and deployment scripts are provided in the repository."

  - **Memory/session sentence** (add to your writeup):

"Smart StudyMate uses an InMemorySessionService for short-term session state and a Memory Bank for optional long-term memory to retain user preferences across sessions."

  - **Gemini usage sentence** (add to your writeup):

"The agent uses Gemini (or another LLM) for core reasoning and content generation in the Notes, Quiz, and Doubt Solver sub-agents."

  ## How to push to GitHub (example)
  ```bash
  git init
  git add .
  git commit -m "Initial Smart StudyMate Agent starter files"
  git branch -M main
  git remote add origin https://github.com/Himanshu-Suthar-15/Smart-StudyMate-Agent.git
  git push -u origin main
  ```

  ## Warning
  Do NOT commit API keys or secrets. Use environment variables or a `.env` file that is listed in `.gitignore`.

