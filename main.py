"""Command-line entry point: python main.py "How do I skip a test?" """
import sys

from app import ask


def main() -> None:
    if len(sys.argv) < 2:
        sys.exit('Usage: python main.py "your question"')
    result = ask(" ".join(sys.argv[1:]))
    print(result.answer)
    print("\nSources:")
    for source in result.sources or ["(none)"]:
        print(f"  - {source}")


if __name__ == "__main__":
    main()
