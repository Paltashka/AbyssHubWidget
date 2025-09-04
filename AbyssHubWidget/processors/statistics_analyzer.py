import pandas as pd
from collections import Counter
from typing import Dict, List, Any


class StatisticsAnalyzer:
    """Statistical analysis of text using pandas"""

    @staticmethod
    def analyze_text_statistics(text: str, words: List[str]) -> Dict[str, Any]:
        sentences = [s.strip() for s in text.split('.') if s.strip()]

        if words:
            word_df = pd.DataFrame({
                'words': words,
                'length': [len(word) for word in words]
            })

            return {
                'total_characters': len(text),
                'total_words': len(words),
                'total_sentences': len(sentences),
                'unique_words': word_df['words'].nunique(),
                'average_word_length': round(word_df['length'].mean(), 2),
                'median_word_length': word_df['length'].median(),
                'longest_word': word_df.loc[word_df['length'].idxmax(), 'words'],
                'most_common_words': dict(Counter(words).most_common(5))
            }
        return {
            'total_characters': len(text), 'total_words': 0, 'total_sentences': len(sentences),
            'unique_words': 0, 'average_word_length': 0, 'median_word_length': 0,
            'longest_word': '', 'most_common_words': {}
        }
