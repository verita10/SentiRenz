"""
Application-wide constants for SentiRenz
"""

# Application Info
APP_NAME = "SentiRenz"
APP_VERSION = "1.0.0"
COMPANY_NAME = "Renz BeautyCare"
COMPANY_ADDRESS = "Jl. Sungai Raya Dalam No. 9, Kubu Raya, Kalimantan Barat"

# Window Settings
WINDOW_WIDTH = 1400
WINDOW_HEIGHT = 800
WINDOW_MIN_WIDTH = 1000
WINDOW_MIN_HEIGHT = 600

# Sentiment Labels
SENTIMENT_LABELS = ["positif", "negatif", "netral"]
SENTIMENT_DISPLAY = {
    "positif": "Positif",
    "negatif": "Negatif",
    "netral": "Netral"
}

# Padding & Spacing
PADDING_SMALL = 5
PADDING_MEDIUM = 10
PADDING_LARGE = 20

# Font Sizes
FONT_SIZE_TITLE = 18
FONT_SIZE_SUBTITLE = 14
FONT_SIZE_NORMAL = 12
FONT_SIZE_SMALL = 10

# Pages
PAGES = {
    "Dashboard": "dashboard",
    "Upload Dataset": "upload",
    "Preprocessing": "preprocessing",
    "Classification": "classification",
    "Evaluation": "evaluation",
    "Search": "search",
    "Wordcloud": "wordcloud"
}
