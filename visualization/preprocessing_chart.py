"""
Preprocessing visualization module for displaying preprocessing results
"""

import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from typing import List, Tuple, Optional
import tkinter as tk

# Set font for unicode support
plt.rcParams['font.sans-serif'] = ['Arial Unicode MS', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False


def create_top_tokens_chart(
    top_tokens: List[Tuple[str, int]],
    title: str = "Top 20 Most Frequent Tokens",
    figsize: Tuple[int, int] = (12, 6)
) -> plt.Figure:
    """
    Create a bar chart of top tokens
    
    Args:
        top_tokens: List of (token, count) tuples
        title: Chart title
        figsize: Figure size (width, height)
        
    Returns:
        matplotlib.figure.Figure: Figure object
    """
    if not top_tokens:
        raise ValueError("No tokens provided")
    
    # Unzip tokens and counts
    tokens, counts = zip(*top_tokens)
    
    # Create figure
    fig, ax = plt.subplots(figsize=figsize)
    
    # Create bar chart
    bars = ax.bar(range(len(tokens)), counts, color='#8E5F8E', edgecolor='#C8A4C8', linewidth=1.5)
    
    # Customize axes
    ax.set_xlabel('Tokens', fontsize=11, fontweight='bold')
    ax.set_ylabel('Frequency', fontsize=11, fontweight='bold')
    ax.set_title(title, fontsize=13, fontweight='bold', pad=20)
    ax.set_xticks(range(len(tokens)))
    ax.set_xticklabels(tokens, rotation=45, ha='right')
    
    # Add value labels on bars
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(height)}',
                ha='center', va='bottom', fontsize=9)
    
    # Add grid
    ax.grid(axis='y', alpha=0.3, linestyle='--')
    ax.set_axisbelow(True)
    
    # Tight layout
    fig.tight_layout()
    
    return fig


def create_text_statistics_chart(
    stats: dict,
    figsize: Tuple[int, int] = (10, 6)
) -> plt.Figure:
    """
    Create a summary visualization of preprocessing statistics
    
    Args:
        stats: Statistics dictionary from preprocessing
        figsize: Figure size
        
    Returns:
        matplotlib.figure.Figure: Figure object
    """
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=figsize)
    
    # 1. Text length reduction
    original_len = stats.get('original_text_length', 0)
    cleaned_len = stats.get('cleaned_text_length', 0)
    
    ax1.bar(['Original', 'Cleaned'], [original_len, cleaned_len], color=['#F44336', '#4CAF50'])
    ax1.set_ylabel('Characters', fontsize=10, fontweight='bold')
    ax1.set_title('Text Length Reduction', fontsize=11, fontweight='bold')
    ax1.grid(axis='y', alpha=0.3)
    
    for i, v in enumerate([original_len, cleaned_len]):
        ax1.text(i, v, str(v), ha='center', va='bottom', fontweight='bold')
    
    # 2. Token reduction
    original_tokens = stats.get('original_token_count', 0)
    final_tokens = stats.get('final_token_count', 0)
    
    ax2.bar(['Original', 'Final'], [original_tokens, final_tokens], color=['#FF9800', '#2196F3'])
    ax2.set_ylabel('Token Count', fontsize=10, fontweight='bold')
    ax2.set_title('Token Reduction', fontsize=11, fontweight='bold')
    ax2.grid(axis='y', alpha=0.3)
    
    for i, v in enumerate([original_tokens, final_tokens]):
        ax2.text(i, v, str(v), ha='center', va='bottom', fontweight='bold')
    
    # 3. Reduction percentages
    text_reduction = stats.get('text_length_reduction_percent', 0)
    token_reduction = stats.get('tokens_removed_percent', 0)
    
    ax3.bar(['Text', 'Tokens'], [text_reduction, token_reduction], color=['#9C27B0', '#E91E63'])
    ax3.set_ylabel('Reduction %', fontsize=10, fontweight='bold')
    ax3.set_title('Reduction Percentage', fontsize=11, fontweight='bold')
    ax3.set_ylim(0, 100)
    ax3.grid(axis='y', alpha=0.3)
    
    for i, v in enumerate([text_reduction, token_reduction]):
        ax3.text(i, v, f'{v}%', ha='center', va='bottom', fontweight='bold')
    
    # 4. Summary text
    ax4.axis('off')
    summary_text = (
        f"Preprocessing Summary\n\n"
        f"Original Characters: {original_len}\n"
        f"Cleaned Characters: {cleaned_len}\n"
        f"Original Tokens: {original_tokens}\n"
        f"Final Tokens: {final_tokens}\n"
        f"Tokens Removed: {stats.get('tokens_removed', 0)}\n"
        f"Reduction Rate: {text_reduction}%"
    )
    ax4.text(0.5, 0.5, summary_text, 
             transform=ax4.transAxes,
             fontsize=10,
             verticalalignment='center',
             horizontalalignment='center',
             bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5),
             family='monospace')
    
    fig.suptitle('Text Preprocessing Statistics', fontsize=13, fontweight='bold', y=0.98)
    fig.tight_layout()
    
    return fig


def display_chart_in_tkinter(
    fig: plt.Figure,
    parent: tk.Widget
) -> FigureCanvasTkAgg:
    """
    Display matplotlib figure in tkinter widget
    
    Args:
        fig: matplotlib Figure
        parent: Parent tkinter widget
        
    Returns:
        FigureCanvasTkAgg: Canvas containing the chart
    """
    canvas = FigureCanvasTkAgg(fig, master=parent)
    canvas.draw()
    return canvas
