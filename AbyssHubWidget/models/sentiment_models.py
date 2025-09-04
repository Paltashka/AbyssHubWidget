from dataclasses import dataclass
from typing import Dict, List, Optional


@dataclass
class SentimentResult:
    original_text: str
    text_length: int
    word_count: int
    sentiment_scores: Dict[str, float]
    emotions: Dict[str, int]
    statistics: Dict
    advanced_stats: Dict
    interpretation: str
    confidence: str
    sentence_analysis: Optional[List[Dict]] = None
    sentence_stats: Optional[Dict] = None
    visualization: Optional[str] = None
    visualization_error: Optional[str] = None
