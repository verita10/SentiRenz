"""
Search page - search and filter classified reviews
"""

import tkinter as tk
from tkinter import messagebox, ttk, filedialog
import pandas as pd
import threading
import os

from ui.styles import colors, fonts
from ui.components.scrollable_frame import ScrollableFrame
from core.state_manager import StateManager
from utils.text_highlighter import TextHighlighter
from config import strings_id as strings


class SearchPage(tk.Frame):
    """Page for searching and filtering classified reviews"""
    
    def __init__(self, parent, **kwargs):
        super().__init__(parent, bg=colors.BG_MAIN, **kwargs)
        self.state_manager = StateManager()
        self.predictions_df = None
        self.filtered_df = None
        self.current_page = 0
        self.reviews_per_page = 10
        self.total_pages = 0
        
        self._create_widgets()
    
    def _create_widgets(self) -> None:
        """Create search page widgets"""
        # Main scrollable container
        scroll_container = ScrollableFrame(self, bg=colors.BG_MAIN)
        scroll_container.pack(fill=tk.BOTH, expand=True)

        main_frame = tk.Frame(scroll_container.get_inner_frame(), bg=colors.BG_MAIN)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Title
        title = tk.Label(
            main_frame,
            text=strings.SEARCH_TITLE,
            font=fonts.get_heading_font(),
            bg=colors.BG_MAIN,
            fg=colors.TEXT_PRIMARY
        )
        title.pack(anchor=tk.W, pady=10)
        
        # Search and filter controls
        self._create_search_controls(main_frame)
        
        # Results frame
        results_frame = tk.Frame(main_frame, bg=colors.BG_MAIN)
        results_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Status label
        self.status_label = tk.Label(
            results_frame,
            text=strings.SEARCH_NO_DATA,
            font=fonts.get_normal_font(),
            bg=colors.BG_MAIN,
            fg=colors.TEXT_SECONDARY
        )
        self.status_label.pack(anchor=tk.W, pady=5)
        
        # Results display
        self.results_container = tk.Frame(results_frame, bg=colors.BG_SECONDARY)
        self.results_container.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Pagination controls
        self._create_pagination_controls(main_frame)
    
    def _create_search_controls(self, parent) -> None:
        """Create search and filter control widgets"""
        controls_frame = tk.LabelFrame(
            parent,
            text=strings.SEARCH_SENTIMENT,
            font=fonts.get_normal_font(),
            bg=colors.BG_SECONDARY,
            fg=colors.TEXT_PRIMARY,
            padx=10,
            pady=10
        )
        controls_frame.pack(fill=tk.X, pady=10)
        
        # Row 1: Keyword search
        keyword_frame = tk.Frame(controls_frame, bg=colors.BG_SECONDARY)
        keyword_frame.pack(fill=tk.X, pady=5)
        
        tk.Label(
            keyword_frame,
            text=strings.SEARCH_KEYWORD,
            font=fonts.get_normal_font(),
            bg=colors.BG_SECONDARY,
            fg=colors.TEXT_PRIMARY
        ).pack(side=tk.LEFT, padx=5)
        
        self.keyword_entry = tk.Entry(keyword_frame, font=fonts.get_normal_font(), width=30)
        self.keyword_entry.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        self.keyword_entry.bind('<KeyRelease>', lambda e: self._on_search_change())
        
        # Row 2: Sentiment filter
        sentiment_frame = tk.Frame(controls_frame, bg=colors.BG_SECONDARY)
        sentiment_frame.pack(fill=tk.X, pady=5)
        
        tk.Label(
            sentiment_frame,
            text=strings.SEARCH_SENTIMENT,
            font=fonts.get_normal_font(),
            bg=colors.BG_SECONDARY,
            fg=colors.TEXT_PRIMARY
        ).pack(side=tk.LEFT, padx=5)
        
        self.sentiment_var = tk.StringVar(value=strings.SEARCH_ALL)
        sentiment_combo = ttk.Combobox(
            sentiment_frame,
            textvariable=self.sentiment_var,
            values=[strings.SEARCH_ALL, strings.SENTIMENT_POSITIVE, strings.SENTIMENT_NEGATIVE, strings.SENTIMENT_NEUTRAL],
            state="readonly",
            width=20
        )
        sentiment_combo.pack(side=tk.LEFT, padx=5)
        sentiment_combo.bind("<<ComboboxSelected>>", lambda e: self._on_search_change())
        
        # Row 3: Sort and export buttons
        button_frame = tk.Frame(controls_frame, bg=colors.BG_SECONDARY)
        button_frame.pack(fill=tk.X, pady=5)
        
        tk.Button(
            button_frame,
            text=strings.SEARCH_BTN,
            font=fonts.get_normal_font(),
            bg=colors.BTN_PRIMARY,
            fg='white',
            command=self._on_search_click,
            padx=15
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            button_frame,
            text=strings.SEARCH_SORT,
            font=fonts.get_normal_font(),
            bg=colors.BTN_SECONDARY,
            fg='white',
            command=self._on_sort_confidence,
            padx=15
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            button_frame,
            text=strings.SEARCH_EXPORT,
            font=fonts.get_normal_font(),
            bg=colors.SUCCESS,
            fg='white',
            command=self._on_export_click,
            padx=15
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            button_frame,
            text=strings.SEARCH_RESET,
            font=fonts.get_normal_font(),
            bg=colors.WARNING,
            fg='white',
            command=self._on_reset_click,
            padx=15
        ).pack(side=tk.LEFT, padx=5)
    
    def _create_pagination_controls(self, parent) -> None:
        """Create pagination controls"""
        self.pagination_frame = tk.Frame(parent, bg=colors.BG_MAIN)
        self.pagination_frame.pack(fill=tk.X, pady=10)
        
        # Left side: info
        self.page_info_label = tk.Label(
            self.pagination_frame,
            text="",
            font=fonts.get_normal_font(),
            bg=colors.BG_MAIN,
            fg=colors.TEXT_SECONDARY
        )
        self.page_info_label.pack(side=tk.LEFT, padx=5)
        
        # Right side: navigation buttons
        button_container = tk.Frame(self.pagination_frame, bg=colors.BG_MAIN)
        button_container.pack(side=tk.RIGHT, padx=5)
        
        tk.Button(
            button_container,
            text=strings.PAGINATION_PREV,
            font=fonts.get_normal_font(),
            bg=colors.BTN_PRIMARY,
            fg='white',
            command=self._on_prev_page,
            padx=10
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            button_container,
            text=strings.PAGINATION_NEXT,
            font=fonts.get_normal_font(),
            bg=colors.BTN_PRIMARY,
            fg='white',
            command=self._on_next_page,
            padx=10
        ).pack(side=tk.LEFT, padx=5)
    
    def update_page(self) -> None:
        """Update page when navigated to"""
        self._load_predictions()
    
    def _load_predictions(self) -> None:
        """Load predictions from state manager"""
        try:
            predictions_df = self.state_manager.get_state('predictions_df')
            
            if predictions_df is None or predictions_df.empty:
                self.status_label.config(
                    text=strings.SEARCH_NO_DATA,
                    fg=colors.WARNING
                )
                return
            
            self.predictions_df = predictions_df.copy()
            self.filtered_df = self.predictions_df.copy()
            self.current_page = 0
            self.total_pages = max(1, (len(self.filtered_df) + self.reviews_per_page - 1) // self.reviews_per_page)
            
            self.status_label.config(
                text=strings.SEARCH_RESULTS.format(count=len(self.predictions_df)),
                fg=colors.SUCCESS
            )
            
            self._display_page()
        
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load predictions: {str(e)}")
    
    def _on_search_change(self) -> None:
        """Handle search/filter changes"""
        self.current_page = 0
        self._apply_filters()
        self._display_page()
    
    def _on_search_click(self) -> None:
        """Handle search button click"""
        self._on_search_change()
    
    def _apply_filters(self) -> None:
        """Apply search and filter criteria"""
        if self.predictions_df is None:
            return
        
        self.filtered_df = self.predictions_df.copy()
        
        # Apply keyword filter
        keyword = self.keyword_entry.get().strip().lower()
        if keyword:
            self.filtered_df = self.filtered_df[
                self.filtered_df['text'].str.lower().str.contains(keyword, na=False)
            ]
        
        # Apply sentiment filter
        sentiment = self.sentiment_var.get()
        if sentiment != strings.SEARCH_ALL:
            # Map Indonesian strings back to original labels for filtering
            sentiment_map = {
                strings.SENTIMENT_POSITIVE: 'positif',
                strings.SENTIMENT_NEGATIVE: 'negatif',
                strings.SENTIMENT_NEUTRAL: 'netral'
            }
            filter_value = sentiment_map.get(sentiment, sentiment)
            self.filtered_df = self.filtered_df[self.filtered_df['prediction'] == filter_value]
        
        # Update total pages
        self.total_pages = max(1, (len(self.filtered_df) + self.reviews_per_page - 1) // self.reviews_per_page)
        
        # Update status
        self.status_label.config(
            text=strings.SEARCH_RESULTS.format(count=len(self.filtered_df)),
            fg=colors.SUCCESS
        )
    
    def _on_sort_confidence(self) -> None:
        """Sort by confidence score"""
        if self.filtered_df is None or self.filtered_df.empty:
            messagebox.showwarning(strings.WARNING, strings.SEARCH_NO_DATA)
            return
        
        self.filtered_df = self.filtered_df.sort_values('confidence', ascending=False)
        self.current_page = 0
        self._display_page()
        self.status_label.config(text=strings.SEARCH_SORTED, fg=colors.SUCCESS)
    
    def _display_page(self) -> None:
        """Display current page of results"""
        if self.filtered_df is None or self.filtered_df.empty:
            self._show_no_results()
            return
        
        # Clear previous content
        for widget in self.results_container.winfo_children():
            widget.destroy()
        
        # Calculate slice
        start_idx = self.current_page * self.reviews_per_page
        end_idx = start_idx + self.reviews_per_page
        page_data = self.filtered_df.iloc[start_idx:end_idx]
        
        # Get search keyword for highlighting
        keyword = self.keyword_entry.get().strip()
        keywords = [keyword] if keyword else []
        
        # Display results
        for idx, row in page_data.iterrows():
            self._create_review_card(row, keywords)
        
        # Update pagination info
        self._update_pagination_info()
    
    def _create_review_card(self, row, keywords) -> None:
        """Create a review card widget"""
        card = tk.Frame(self.results_container, bg='white', relief=tk.SUNKEN, bd=1)
        card.pack(fill=tk.X, pady=5, padx=5)
        
        # Top section: Text with highlighting
        text_frame = tk.Frame(card, bg='white')
        text_frame.pack(fill=tk.X, padx=10, pady=8)
        
        # Truncate and highlight text
        text = row['text']
        max_display = 150
        if len(text) > max_display:
            text_display = text[:max_display] + "..."
        else:
            text_display = text
        
        # Highlight keywords
        if keywords:
            text_display = TextHighlighter.highlight_keywords(text_display, keywords, "<", ">")
        
        text_label = tk.Label(
            text_frame,
            text=text_display.replace("<", "").replace(">", ""),  # Remove highlight tags for plain display
            font=fonts.get_normal_font(),
            bg='white',
            fg=colors.TEXT_PRIMARY,
            wraplength=400,
            justify=tk.LEFT
        )
        text_label.pack(anchor=tk.W)
        
        # Bottom section: Metadata
        meta_frame = tk.Frame(card, bg='#f0f0f0')
        meta_frame.pack(fill=tk.X, padx=10, pady=5)
        
        # Sentiment badge
        sentiment = row['prediction']
        sentiment_colors = {
            'positif': '#2ecc71',
            'negatif': '#e74c3c',
            'netral': '#95a5a6'
        }
        badge_color = sentiment_colors.get(sentiment, '#7f8c8d')
        
        sentiment_badge = tk.Label(
            meta_frame,
            text=f"  {sentiment.upper()}  ",
            font=('Arial', 10, 'bold'),
            bg=badge_color,
            fg='white',
            padx=8,
            pady=3
        )
        sentiment_badge.pack(side=tk.LEFT, padx=5, pady=3)
        
        # Confidence score
        confidence = row.get('confidence', 0)
        conf_label = tk.Label(
            meta_frame,
            text=f"{strings.REVIEW_CONFIDENCE}: {confidence:.2%}",
            font=fonts.get_normal_font(),
            bg='#f0f0f0',
            fg=colors.TEXT_SECONDARY
        )
        conf_label.pack(side=tk.LEFT, padx=10, pady=3)
    
    def _show_no_results(self) -> None:
        """Show no results message"""
        for widget in self.results_container.winfo_children():
            widget.destroy()
        
        no_results = tk.Label(
            self.results_container,
            text=strings.SEARCH_NO_RESULTS,
            font=fonts.get_normal_font(),
            bg=colors.BG_SECONDARY,
            fg=colors.TEXT_SECONDARY,
            pady=20
        )
        no_results.pack()
    
    def _update_pagination_info(self) -> None:
        """Update pagination information"""
        if self.total_pages == 0:
            info_text = strings.PAGINATION_NO_PAGES
        else:
            info_text = strings.PAGINATION_PAGE.format(page=self.current_page + 1, total=self.total_pages, count=len(self.filtered_df))
        
        self.page_info_label.config(text=info_text)
    
    def _on_prev_page(self) -> None:
        """Go to previous page"""
        if self.current_page > 0:
            self.current_page -= 1
            self._display_page()
    
    def _on_next_page(self) -> None:
        """Go to next page"""
        if self.current_page < self.total_pages - 1:
            self.current_page += 1
            self._display_page()
    
    def _on_export_click(self) -> None:
        """Export search results to CSV"""
        if self.filtered_df is None or self.filtered_df.empty:
            messagebox.showwarning(strings.WARNING, strings.SEARCH_NO_DATA)
            return
        
        # Ask for file location
        filepath = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
            initialfile=f"search_results_{pd.Timestamp.now().strftime('%Y%m%d_%H%M%S')}.csv"
        )
        
        if not filepath:
            return
        
        try:
            self.filtered_df.to_csv(filepath, index=False, encoding='utf-8')
            messagebox.showinfo(strings.SUCCESS, strings.EXPORT_SUCCESS.format(path=filepath))
            self.status_label.config(text=strings.STATUS_SUCCESS.format(message=f"Diekspor {len(self.filtered_df)} hasil"), fg=colors.SUCCESS)
        
        except Exception as e:
            messagebox.showerror(strings.ERROR, strings.EXPORT_ERROR.format(error=str(e)))
    
    def _on_reset_click(self) -> None:
        """Reset all filters"""
        self.keyword_entry.delete(0, tk.END)
        self.sentiment_var.set(strings.SEARCH_ALL)
        self.current_page = 0
        
        if self.predictions_df is not None:
            self.filtered_df = self.predictions_df.copy()
            self.total_pages = max(1, (len(self.filtered_df) + self.reviews_per_page - 1) // self.reviews_per_page)
        
        self._display_page()
        self.status_label.config(text=strings.SEARCH_RESET_MSG, fg=colors.SUCCESS)
