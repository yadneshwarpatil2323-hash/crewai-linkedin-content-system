"""
Entry point for the CrewAI LinkedIn Content System.

Usage:
    python main.py "your topic here"

If no topic is passed as an argument, you'll be prompted for one.
"""

import sys
import os
from datetime import datetime
try:
    from dotenv import load_dotenv
except ModuleNotFoundError:
    def load_dotenv():
        """Load simple KEY=VALUE entries without requiring python-dotenv."""
        env_path = os.path.join(os.path.dirname(__file__), ".env")
        if not os.path.isfile(env_path):
            return

        with open(env_path, encoding="utf-8") as env_file:
            for line in env_file:
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                key, value = line.split("=", 1)
                os.environ.setdefault(key.strip(), value.strip().strip('"\''))

load_dotenv()  # loads GROQ_API_KEY (and OPENAI_API_KEY if set) from .env

from crew import build_crew  # noqa: E402  (import after load_dotenv on purpose)


def main():
    if not os.getenv("GROQ_API_KEY"):
        print(
            "ERROR: GROQ_API_KEY is not set.\n"
            "Create a .env file in this folder with:\n"
            "  GROQ_API_KEY=your_key_here\n"
        )
        sys.exit(1)

    if len(sys.argv) > 1:
        topic = " ".join(sys.argv[1:])
    else:
        topic = input("What topic should the crew write a LinkedIn post about? ").strip()

    if not topic:
        print("No topic provided, exiting.")
        sys.exit(1)

    print(f"\nRunning crew on topic: {topic}\n{'-' * 50}\n")

    crew = build_crew(topic)
    result = crew.kickoff()

    # Save the final output to a timestamped file
    os.makedirs("output", exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    out_path = os.path.join("output", f"post_{timestamp}.md")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(str(result))

    print(f"\n{'-' * 50}\nDone. Output saved to: {out_path}\n")
    print(result)


if __name__ == "__main__":
    main()
