# Advanced Sentiment Analysis Widget

## Project Purpose
This project is designed for **text analysis** at both the word and text level, determining **sentiment** and **emotions**, with full visualization. It allows users to quickly evaluate whether the text is positive, negative, or neutral, and provides statistical insights and graphical representations.

---

## Functionality

1. **Text Preprocessing (TextProcessor)**
   - Removes punctuation and converts text to lowercase.
   - Splits text into words and removes short words (less than 3 characters).
   - Implemented via the `TextProcessor.preprocess_text` method.

2. **Sentiment Analysis (SentimentAnalyzer)**
   - Counts positive, negative, and neutral words.
   - Computes a **compound score** ranging from [-1, 1] to represent overall sentiment.
   - Determines textual interpretation (Very Positive, Positive, Neutral, Negative, Very Negative) and confidence level (Low/Medium/High).

3. **Emotion Detection**
   - Identifies words corresponding to different emotions using `emotion_keywords` dictionaries.
   - Returns a dictionary with counts for each emotion.

4. **Text Statistics (StatisticsAnalyzer)**
   - Computes total characters, words, unique words, sentences.
   - Calculates average and median word length, longest word, and most common words.
   - Additional metrics: positive/negative word ratio, standard deviation of word lengths, vocabulary richness.

5. **Visualization (Charts & Dashboard)**
   - **Pie Chart**: sentiment distribution (positive, negative, neutral).
   - **Bar Chart**: detected emotions in the text.
   - **Histogram**: word length distribution with mean line.
   - **Horizontal Bar Chart**: overall sentiment (compound score).
   - **Bar Chart**: word length categories (Short, Medium, Long, Very Long).
   - **Horizontal Bar Chart**: most frequent words.
   - Uses `matplotlib`, `seaborn`, `pandas`, `numpy`.
   - Graphs are saved in **Base64 format** for easy integration.

6. **User Interface (CLI)**
   - Allows input of custom text or uses a **default example**.
   - Option to include/exclude visualizations.
   - Option to select analysis depth (standard/detailed).

---

## Technologies Used
- **Python 3.10+**
- **NLTK** – for NLP.
- **pandas** – for data analysis and processing.
- **matplotlib & seaborn** – for data visualization.
- **re (Regular Expressions)** – for text cleaning.
- **Base64** – for saving charts in a text format.
- **dataclasses** – for structured storage of analysis results (`SentimentResult`).
- **Warnings & matplotlib settings** – for clean console output and Unicode support.

---

## Code Structure

1. `main.py` – main execution file, CLI, and result printing.
2. `processors.text_processor` – text preprocessing.
3. `sentiment_analyzer` – sentiment and emotion analysis.
4. `processors.statistics_analyzer` – text statistical analysis.
5. `visualization.chart_generator` – chart and dashboard generation.
6. `models.sentiment_models` – storing analysis results in a dataclass.

---

## Output

- Returns a `SentimentResult` object containing:
  - Text length, word count
  - Sentiment scores (positive, negative, neutral, compound)
  - Detected emotions
  - Text statistics
  - Advanced statistics
  - Interpretation and confidence level
  - Base64 charts (if visualization enabled)

- Console output shows a **detailed report** in tabular format.


