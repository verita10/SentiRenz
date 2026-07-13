"""
Dashboard page - shows application overview and statistics
"""

import tkinter as tk
from ui.styles import colors, fonts
from ui.components.scrollable_frame import ScrollableFrame
from core.state_manager import StateManager
from config import strings_id as strings


class DashboardPage(tk.Frame):
    """Dashboard page displaying overview and statistics"""
    
    def __init__(self, parent, **kwargs):
        super().__init__(parent, bg=colors.BG_MAIN, **kwargs)
        self.state_manager = StateManager()
        self.stats_container = None
        self._create_widgets()
    
    def _create_widgets(self) -> None:
        """Create dashboard widgets"""
        # Create scrollable container
        scroll_container = ScrollableFrame(self, bg=colors.BG_MAIN)
        scroll_container.pack(fill=tk.BOTH, expand=True)
        
        # Main container inside scrollable frame
        main_container = scroll_container.get_inner_frame()
        
        # Welcome section
        welcome_frame = tk.Frame(main_container, bg=colors.WHITE, relief=tk.RAISED, bd=1)
        welcome_frame.pack(fill=tk.X, pady=10, padx=15)
        
        welcome_label = tk.Label(
            welcome_frame,
            text=strings.DASHBOARD_WELCOME_LONG,
            font=fonts.get_subtitle_font(),
            bg=colors.WHITE,
            fg=colors.TEXT_PRIMARY
        )
        welcome_label.pack(anchor=tk.W, padx=15, pady=10)
        
        description = tk.Label(
            welcome_frame,
            text=strings.DASHBOARD_DESC,
            font=fonts.get_normal_font(),
            bg=colors.WHITE,
            fg=colors.TEXT_SECONDARY
        )
        description.pack(anchor=tk.W, padx=15, pady=5)
        
        # Company info section
        company_frame = tk.Frame(main_container, bg=colors.WHITE, relief=tk.RAISED, bd=1)
        company_frame.pack(fill=tk.X, pady=(0, 10), padx=15)
        
        company_title = tk.Label(
            company_frame,
            text="ℹ️  Informasi Perusahaan",
            font=fonts.get_bold_font(),
            bg=colors.WHITE,
            fg=colors.TEXT_PRIMARY
        )
        company_title.pack(anchor=tk.W, padx=15, pady=(10, 5))
        
        company_info = tk.Label(
            company_frame,
            text="Renz BeautyCare\nJl. Sungai Raya Dalam No. 9, Kubu Raya, Kalimantan Barat",
            font=fonts.get_normal_font(),
            bg=colors.WHITE,
            fg=colors.TEXT_SECONDARY,
            justify=tk.LEFT
        )
        company_info.pack(anchor=tk.W, padx=15, pady=(0, 10))
        
        # Statistics section
        stats_title = tk.Label(
            main_container,
            text=strings.DASHBOARD_STATISTICS_LABEL,
            font=fonts.get_heading_font(),
            bg=colors.BG_MAIN,
            fg=colors.TEXT_PRIMARY
        )
        stats_title.pack(anchor=tk.W, padx=15, pady=(15, 10))
        
        # Statistics container (will be updated dynamically)
        self.stats_container = tk.Frame(main_container, bg=colors.BG_MAIN)
        self.stats_container.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 15))
        
        # Initial placeholder
        self._show_placeholder()
    
    def _show_placeholder(self) -> None:
        """Show placeholder when no data is available"""
        for widget in self.stats_container.winfo_children():
            widget.destroy()
        
        placeholder = tk.Label(
            self.stats_container,
            text=strings.DASHBOARD_NO_DATA_MSG,
            font=fonts.get_normal_font(),
            bg=colors.BG_MAIN,
            fg=colors.TEXT_SECONDARY
        )
        placeholder.pack(anchor=tk.W, pady=20)
    
    def _create_stat_card(self, parent, title: str, value: str, color: str = colors.INFO_BLUE) -> None:
        """Create a statistics card"""
        card = tk.Frame(parent, bg=colors.WHITE, relief=tk.RAISED, bd=1)
        card.pack(fill=tk.X, pady=5)
        
        # Left side - color bar
        color_bar = tk.Frame(card, bg=color, width=5)
        color_bar.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        
        # Right side - content
        content = tk.Frame(card, bg=colors.WHITE)
        content.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        title_label = tk.Label(
            content,
            text=title,
            font=fonts.get_small_font(),
            bg=colors.WHITE,
            fg=colors.TEXT_SECONDARY
        )
        title_label.pack(anchor=tk.W)
        
        value_label = tk.Label(
            content,
            text=value,
            font=fonts.get_title_font(),
            bg=colors.WHITE,
            fg=color
        )
        value_label.pack(anchor=tk.W)
    
    def update_page(self) -> None:
        """Update dashboard statistics from state manager"""
        # Clear previous stats
        for widget in self.stats_container.winfo_children():
            widget.destroy()
        
        raw_df = self.state_manager.get_state('raw_dataset')
        processed_df = self.state_manager.get_state('processed_dataset')
        predictions_df = self.state_manager.get_state('predictions_df')
        metrics = self.state_manager.get_state('metrics')
        
        # Check what data is available
        has_raw = raw_df is not None and not raw_df.empty
        has_processed = processed_df is not None and not processed_df.empty
        has_predictions = predictions_df is not None and not predictions_df.empty
        has_metrics = metrics is not None and len(metrics) > 0
        
        if not has_raw and not has_processed and not has_predictions:
            # No data at all
            self._show_placeholder()
            return
        
        # Show dataset statistics
        if has_raw:
            self._create_stat_card(
                self.stats_container,
                "📊 " + strings.STATS_TOTAL_REVIEWS,
                str(len(raw_df)),
                colors.INFO_BLUE
            )
        
        # Show processed dataset info
        if has_processed:
            self._create_stat_card(
                self.stats_container,
                "✓ Data yang Diproses",
                f"{len(processed_df)} baris",
                colors.SUCCESS_GREEN
            )
        
        # Show sentiment distribution if predictions are available
        if has_predictions:
            try:
                # Count sentiments
                sentiment_counts = predictions_df['prediction'].value_counts().to_dict()
                
                positif_count = sentiment_counts.get('positif', 0)
                negatif_count = sentiment_counts.get('negatif', 0)
                netral_count = sentiment_counts.get('netral', 0)
                
                total = len(predictions_df)
                
                # Create sentiment cards
                self._create_stat_card(
                    self.stats_container,
                    "😊 " + strings.SENTIMENT_POSITIVE,
                    f"{positif_count} ({positif_count/total*100:.1f}%)" if total > 0 else "0",
                    colors.SUCCESS_GREEN
                )
                
                self._create_stat_card(
                    self.stats_container,
                    "😔 " + strings.SENTIMENT_NEGATIVE,
                    f"{negatif_count} ({negatif_count/total*100:.1f}%)" if total > 0 else "0",
                    colors.ERROR_RED
                )
                
                self._create_stat_card(
                    self.stats_container,
                    "😐 " + strings.SENTIMENT_NEUTRAL,
                    f"{netral_count} ({netral_count/total*100:.1f}%)" if total > 0 else "0",
                    colors.WARNING_ORANGE
                )
            except Exception as e:
                print(f"Error displaying sentiment distribution: {e}")
        
        # Show model accuracy if available
        if has_metrics:
            try:
                accuracy = metrics.get('accuracy', 0)
                self._create_stat_card(
                    self.stats_container,
                    "🎯 Akurasi Model",
                    f"{accuracy*100:.2f}%",
                    colors.INFO_BLUE
                )
            except Exception as e:
                print(f"Error displaying accuracy: {e}")
