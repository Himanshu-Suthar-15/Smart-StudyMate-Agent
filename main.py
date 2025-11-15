"""Smart StudyMate Agent - minimal starter CLI and FastAPI app placeholder."""
import argparse
from agents.router import RouterAgent

def main():
    parser = argparse.ArgumentParser(description='Smart StudyMate Agent starter')
    parser.add_argument('--run-server', action='store_true', help='Run the FastAPI demo server')
    args = parser.parse_args()
    router = RouterAgent()
    # demo: simple route
    demo_input = 'Summarize: Explain normalization in DBMS.'
    print('Demo input:', demo_input)
    print('Router output:')
    print(router.route(demo_input))

if __name__ == '__main__':
    main()
