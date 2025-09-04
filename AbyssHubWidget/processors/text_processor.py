import re
from typing import List


class TextProcessor:
    """Preliminary text processing"""

    @staticmethod
    def preprocess_text(text: str) -> List[str]:
        text = re.sub(r'[^\w\s]', '', text.lower())
        return [word for word in text.split() if len(word) > 2]
