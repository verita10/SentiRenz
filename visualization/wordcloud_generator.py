"""
Wordcloud generator for text visualization
"""

import pandas as pd
from wordcloud import WordCloud
import matplotlib.pyplot as plt
import io
import base64
from typing import Optional


class WordCloudGenerator:
    """Generate wordcloud from text data"""
    
    def __init__(self, width: int = 800, height: int = 600, background_color: str = "white"):
        """
        Initialize wordcloud generator
        
        Args:
            width: Width of wordcloud image
            height: Height of wordcloud image
            background_color: Background color
        """
        self.width = width
        self.height = height
        self.background_color = background_color
    
    def generate_from_text(self, text: str, colormap: str = "viridis") -> Optional[WordCloud]:
        """
        Generate wordcloud from text string
        
        Args:
            text: Text to generate wordcloud from
            colormap: Colormap to use
            
        Returns:
            WordCloud object or None if generation fails
        """
        try:
            if not text or not text.strip():
                return None
            
            wordcloud = WordCloud(
                width=self.width,
                height=self.height,
                background_color=self.background_color,
                colormap=colormap,
                prefer_horizontal=0.7,
                relative_scaling=0.5,
                min_font_size=10,
                collocations=False
            ).generate(text)
            
            return wordcloud
        except Exception as e:
            print(f"Error generating wordcloud: {e}")
            return None
    
    def generate_from_dataframe(
        self, 
        df: pd.DataFrame, 
        text_column: str,
        colormap: str = "viridis",
        sentiment_filter: Optional[str] = None,
        sentiment_column: str = "prediction"
    ) -> Optional[WordCloud]:
        """
        Generate wordcloud from DataFrame
        
        Args:
            df: DataFrame with text data
            text_column: Column name containing text
            colormap: Colormap to use
            sentiment_filter: Optional sentiment filter (positif, negatif, netral)
            sentiment_column: Column name for sentiment values (default: "prediction")
            
        Returns:
            WordCloud object or None if generation fails
        """
        try:
            # Filter by sentiment if specified
            filtered_df = df
            if sentiment_filter and sentiment_column in df.columns:
                filtered_df = df[df[sentiment_column].str.lower() == sentiment_filter.lower()]
            
            if filtered_df.empty or text_column not in filtered_df.columns:
                return None
            
            # Combine all text
            combined_text = " ".join(filtered_df[text_column].astype(str).tolist())
            
            return self.generate_from_text(combined_text, colormap)
        except Exception as e:
            print(f"Error generating wordcloud from dataframe: {e}")
            return None
    
    def save_to_file(self, wordcloud: WordCloud, filepath: str) -> bool:
        """
        Save wordcloud to file
        
        Args:
            wordcloud: WordCloud object
            filepath: Path to save image
            
        Returns:
            True if successful, False otherwise
        """
        try:
            if wordcloud is None:
                return False
            
            wordcloud.to_file(filepath)
            return True
        except Exception as e:
            print(f"Error saving wordcloud: {e}")
            return False
    
    def get_image_as_base64(self, wordcloud: WordCloud) -> Optional[str]:
        """
        Get wordcloud image as base64 string
        
        Args:
            wordcloud: WordCloud object
            
        Returns:
            Base64 encoded image string or None
        """
        try:
            if wordcloud is None:
                return None
            
            # Create figure
            fig, ax = plt.subplots(figsize=(10, 8), dpi=100)
            ax.imshow(wordcloud, interpolation="bilinear")
            ax.axis("off")
            fig.tight_layout(pad=0)
            
            # Save to bytes
            img_buffer = io.BytesIO()
            fig.savefig(img_buffer, format='png', bbox_inches='tight', dpi=100)
            img_buffer.seek(0)
            
            # Convert to base64
            img_base64 = base64.b64encode(img_buffer.read()).decode('utf-8')
            
            plt.close(fig)
            
            return img_base64
        except Exception as e:
            print(f"Error converting wordcloud to base64: {e}")
            return None
    
    def get_wordcloud_image(self, wordcloud: WordCloud) -> Optional[object]:
        """
        Get wordcloud as PIL image
        
        Args:
            wordcloud: WordCloud object
            
        Returns:
            PIL Image object or None
        """
        try:
            if wordcloud is None:
                return None
            
            return wordcloud.to_image()
        except Exception as e:
            print(f"Error getting wordcloud image: {e}")
            return None
