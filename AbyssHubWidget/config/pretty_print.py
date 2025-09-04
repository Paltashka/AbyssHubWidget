from tabulate import tabulate
from nltk.sentiment import SentimentIntensityAnalyzer


def pretty_print_results(result, depth="detailed"):
    print("\n  SENTIMENT ANALYSIS REPORT")
    print("=" * 60)

    print(f"  Text length: {result.text_length} chars")
    print(f"  Word count: {result.word_count}")
    print(f"  Confidence: {result.confidence}")
    print(f"  Interpretation: {result.interpretation}")

    print("\n  Sentiment Scores:")
    for key, value in result.sentiment_scores.items():
        print(f"  {key.capitalize():<9}: {value:.3f}")

    if any(result.emotions.values()):
        print("\n  Detected Emotions:")
        for emotion, count in result.emotions.items():
            if count > 0:
                print(f"  {emotion.capitalize():<10}: {count}")
    else:
        print("\n  Detected Emotions: None")

    # --- Text stats ---
    print("\n  Text Statistics:")
    stats_table = [
        ["Total characters", result.statistics['total_characters']],
        ["Total words", result.statistics['total_words']],
        ["Total sentences", result.statistics['total_sentences']],
        ["Unique words", result.statistics['unique_words']],
        ["Avg word length", f"{result.statistics['average_word_length']:.2f}"],
        ["Median word length", result.statistics['median_word_length']],
        ["Longest word", result.statistics['longest_word']],
    ]
    print(tabulate(stats_table, headers=["Metric", "Value"], tablefmt="fancy_grid"))

    if result.statistics['most_common_words']:
        print("\n  Most Frequent Words:")
        top_words_table = [
            [word, freq] for word, freq in result.statistics['most_common_words'].items()
        ]
        print(tabulate(top_words_table, headers=["Word", "Frequency"], tablefmt="github"))

    # --- Sentence-level analysis (only in detailed mode) ---
    if depth == "detailed":
        sia = SentimentIntensityAnalyzer()
        sentences = [s.strip() for s in result.original_text.split('.') if s.strip()]

        scored = [(s, sia.polarity_scores(s)['compound']) for s in sentences]
        most_positive = sorted(scored, key=lambda x: x[1], reverse=True)[:3]
        most_negative = sorted(scored, key=lambda x: x[1])[:3]

        print("\n  Sentence-Level Analysis")
        print(tabulate(most_positive, headers=["Most Positive Sentences", "Score"], tablefmt="grid"))
        print(tabulate(most_negative, headers=["Most Negative Sentences", "Score"], tablefmt="grid"))