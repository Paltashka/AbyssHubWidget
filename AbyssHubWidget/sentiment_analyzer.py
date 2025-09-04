import pandas as pd

from config.word_dictionaries import positive_words, negative_words, emotion_keywords
from processors.text_processor import TextProcessor
from processors.statistics_analyzer import StatisticsAnalyzer
from visualization.chart_generator import ChartGenerator
from models.sentiment_models import SentimentResult


class SentimentAnalyzer:
    def __init__(self):
        self.positive_words = positive_words
        self.negative_words = negative_words
        self.emotion_keywords = emotion_keywords

    def calculate_sentiment_score(self, words):
        pos = sum(1 for w in words if w in self.positive_words)
        neg = sum(1 for w in words if w in self.negative_words)
        total = len(words)

        if total == 0:
            return {'positive': 0, 'negative': 0, 'neutral': 0, 'compound': 0}

        positive_ratio = pos / total
        negative_ratio = neg / total
        neutral_ratio = max(0, 1 - positive_ratio - negative_ratio)
        compound = (pos - neg) / max(1, total * 0.5)
        compound = max(-1, min(1, compound))

        return {'positive': round(positive_ratio, 3),
                'negative': round(negative_ratio, 3),
                'neutral': round(neutral_ratio, 3),
                'compound': round(compound, 3)}

    def detect_emotions(self, words):
        return {emotion: sum(1 for w in words if w in kws)
                for emotion, kws in self.emotion_keywords.items()}

    def get_sentiment_interpretation(self, compound: float) -> str:
        if compound >= 0.5:
            return "  Very Positive - Strong positive sentiment"
        elif compound >= 0.1:
            return "  Positive - Leans positive"
        elif compound > -0.1:
            return "  Neutral - Balanced sentiment"
        elif compound > -0.5:
            return "  Negative - Leans negative"
        else:
            return "  Very Negative - Strong negative sentiment"

    def analyze(self, text: str, include_visualization=True, analysis_depth="standard") -> SentimentResult:
        if not text.strip():
            return SentimentResult(0, 0, {}, {}, {}, {}, "No text", "Low")

        words = TextProcessor.preprocess_text(text)
        sentiment = self.calculate_sentiment_score(words)
        emotions = self.detect_emotions(words)
        stats = StatisticsAnalyzer.analyze_text_statistics(text, words)

        if words:
            df = pd.DataFrame({
                'words': words,
                'length': [len(w) for w in words],
                'is_positive': [w in self.positive_words for w in words],
                'is_negative': [w in self.negative_words for w in words]
            })
            advanced_stats = {
                'positive_word_ratio': df['is_positive'].mean(),
                'negative_word_ratio': df['is_negative'].mean(),
                'word_length_std': df['length'].std(),
                'vocabulary_richness': len(set(words)) / len(words)
            }
        else:
            advanced_stats = {'positive_word_ratio': 0, 'negative_word_ratio': 0,
                              'word_length_std': 0, 'vocabulary_richness': 0}

        interpretation = self.get_sentiment_interpretation(sentiment['compound'])
        confidence = "High" if abs(sentiment['compound']) > 0.3 else "Medium" if abs(sentiment['compound']) > 0.1 else "Low"

        visualization = None
        vis_error = None
        if include_visualization:
            try:
                visualization = ChartGenerator.generate_visualization(sentiment, emotions, stats, words)
            except Exception as e:
                vis_error = str(e)

        return SentimentResult(
            original_text=text,
            text_length=len(text), word_count=len(words),
            sentiment_scores=sentiment, emotions=emotions,
            statistics=stats, advanced_stats=advanced_stats,
            interpretation=interpretation, confidence=confidence,
            visualization=visualization, visualization_error=vis_error
        )