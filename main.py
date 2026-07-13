"""
SentiRenz - Sentiment Analysis Application for Renz BeautyCare
Main entry point for the application
"""

import sys
from pathlib import Path

# Add project root to path
PROJECT_ROOT = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
sys.path.insert(0, str(PROJECT_ROOT))

# Configure matplotlib before any UI/visualization module imports pyplot.
import matplotlib
matplotlib.use("TkAgg")

from preprocessing.nltk_resources import configure_nltk_data_path

# Import and run the main window
from ui.main_window import MainWindow


def main():
    """Main application entry point"""
    try:
        configure_nltk_data_path()
        app = MainWindow()
        app.run()
    except Exception as e:
        print(f"Error starting application: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
