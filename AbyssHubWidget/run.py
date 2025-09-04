import json

from config.pretty_print import pretty_print_results
from config.matplotlib_config import setup_matplotlib
from sentiment_analyzer import SentimentAnalyzer

setup_matplotlib()


def main():
    print("  Advanced Sentiment Analysis Widget")
    print("=" * 60)

    default_text = (
        "I love this amazing product! It's wonderful. "
        "Sometimes I worry about the price, but overall fantastic."
    )

    text = input("Enter text (or press Enter for demo): ").strip()

    if not text:
        text = default_text
        print(f"  Using default text: {text}\n")
    else:
        text = text.strip()

    include_viz = input("Include visualization? (y/n, default: y): ").lower() != "n"

    depth = input("Analysis depth (standard/detailed, default: detailed): ").lower()
    if depth not in ["standard", "detailed"]:
        depth = "detailed"

    analyzer = SentimentAnalyzer()
    result = analyzer.analyze(text, include_viz, depth)

    pretty_print_results(result)


if __name__ == "__main__":
    main()
