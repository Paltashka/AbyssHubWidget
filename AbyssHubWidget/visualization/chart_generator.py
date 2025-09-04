import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
import io
import base64
from collections import Counter
from typing import Dict, List


class ChartGenerator:
    """Generation of visualization"""

    @staticmethod
    def generate_visualization(sentiment_scores: Dict, emotions: Dict, stats: Dict, words: List[str]) -> str:
        sentiment_data = {
            'Type': ['Positive', 'Negative', 'Neutral'],
            'Percentage': [sentiment_scores['positive'] * 100,
                           sentiment_scores['negative'] * 100,
                           sentiment_scores['neutral'] * 100]
        }
        sentiment_df = pd.DataFrame(sentiment_data)
        emotions_filtered = {k: v for k, v in emotions.items() if v > 0}

        plt.style.use('default')
        fig, axes = plt.subplots(2, 3, figsize=(18, 14))
        fig.suptitle('Advanced Text Sentiment Analysis Dashboard', fontsize=22, fontweight='bold')
        plt.subplots_adjust(top=0.88, hspace=0.4, wspace=0.4)

        # 1) Pie chart (sentiment distribution)
        ax1 = axes[0, 0]
        ax1.pie(sentiment_df['Percentage'], labels=sentiment_df['Type'],
                colors=['#2ecc71', '#e74c3c', '#95a5a6'],
                autopct='%1.1f%%', startangle=90, explode=(0.05, 0.05, 0.05),
                textprops={'fontsize': 12})
        ax1.set_title('Sentiment Distribution', fontsize=16, fontweight='bold')

        # 2) Emotions
        ax2 = axes[0, 1]
        if emotions_filtered:
            ax2.bar(emotions_filtered.keys(), emotions_filtered.values(),
                    color=sns.color_palette("Set2", len(emotions_filtered)))
        else:
            ax2.text(0.5, 0.5, 'No strong emotions detected', ha='center', va='center',
                     transform=ax2.transAxes, fontsize=12)
        ax2.set_title('Detected Emotions', fontsize=16, fontweight='bold')
        plt.setp(ax2.get_xticklabels(), rotation=45, ha='right', fontsize=12)

        # 3) Word length histogram
        ax3 = axes[0, 2]
        if words:
            lengths = [len(w) for w in words]
            ax3.hist(lengths, bins=15, color='lightgreen', alpha=0.7, edgecolor='black')
            ax3.axvline(np.mean(lengths), color='red', linestyle='--',
                        label=f'Mean: {np.mean(lengths):.1f}')
            ax3.legend(fontsize=11)
            ax3.set_title('Word Length Distribution', fontsize=16, fontweight='bold')
        else:
            ax3.text(0.5, 0.5, 'No words to analyze', ha='center', va='center',
                     transform=ax3.transAxes, fontsize=12)

        # 4) Overall sentiment score
        ax4 = axes[1, 0]
        compound = sentiment_scores['compound']
        color = '#e74c3c' if compound < -0.3 else '#f39c12' if abs(compound) <= 0.3 else '#2ecc71'
        ax4.barh(['Sentiment'], [compound], color=color)
        ax4.axvline(x=0, color='black', linestyle='--', alpha=0.7)
        ax4.set_xlim(-1, 1)
        ax4.set_title('Overall Sentiment Score', fontsize=16, fontweight='bold')

        # 5) Word categories
        ax5 = axes[1, 1]
        if words:
            categories = []
            for w in words:
                l = len(w)
                if l <= 3:
                    categories.append('Short')
                elif l <= 6:
                    categories.append('Medium')
                elif l <= 10:
                    categories.append('Long')
                else:
                    categories.append('Very Long')
            counts = Counter(categories)
            colors = {
                'Short': 'lightblue', 'Medium': 'lightgreen',
                'Long': 'lightcoral', 'Very Long': 'lightsalmon'
            }
            ax5.bar(counts.keys(), counts.values(),
                    color=[colors[c] for c in counts.keys()])
            ax5.set_title('Word Categories', fontsize=16, fontweight='bold')

        # 6) Top words
        ax6 = axes[1, 2]
        if stats['most_common_words']:
            words_list = list(stats['most_common_words'].keys())
            freqs = list(stats['most_common_words'].values())
            ax6.barh(words_list, freqs, color=sns.color_palette("viridis", len(words_list)))
            ax6.set_title('Most Frequent Words', fontsize=16, fontweight='bold')
        else:
            ax6.text(0.5, 0.5, 'No frequent words', ha='center', va='center',
                     transform=ax6.transAxes, fontsize=12)

        plt.show()

        buffer = io.BytesIO()
        plt.savefig(buffer, format='png', dpi=150, bbox_inches='tight', facecolor='white')
        buffer.seek(0)
        plot_data = buffer.getvalue()
        buffer.close()
        plt.close(fig)

        return base64.b64encode(plot_data).decode()
