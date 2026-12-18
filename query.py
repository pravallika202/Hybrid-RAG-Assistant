"""Ask a question from the command line:  python query.py "your question" """
import sys

from main import main

if __name__ == "__main__":
    sys.argv = [sys.argv[0], "ask", " ".join(sys.argv[1:])]
    sys.exit(main())