"""
Utility for creating responsive scrollable frames in Tkinter
"""

import tkinter as tk
from tkinter import ttk
from ui.styles import colors


class ScrollableFrame(tk.Frame):
    """
    A scrollable frame widget that automatically handles scrolling
    for content that exceeds the viewport height/width
    """
    
    def __init__(self, parent, **kwargs):
        """
        Initialize scrollable frame
        
        Args:
            parent: Parent widget
            **kwargs: Additional Frame arguments
        """
        super().__init__(parent, **kwargs)
        self._bindtag = f"{self.__class__.__name__}{id(self)}"
        self._drag_start_y = None
        self._drag_start_view = None
        self._is_dragging = False
        bg_color = kwargs.get('bg', colors.BG_MAIN)
        
        # Create canvas with scrollbar
        self.canvas = tk.Canvas(
            self,
            bg=bg_color,
            highlightthickness=0,
            relief=tk.FLAT
        )
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(
            self,
            orient=tk.VERTICAL,
            command=self.canvas.yview
        )
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Configure canvas scrolling
        self.canvas.configure(yscrollcommand=scrollbar.set)
        
        # Create inner frame for content
        self.inner_frame = tk.Frame(
            self.canvas,
            bg=bg_color
        )
        self.canvas_window = self.canvas.create_window(
            0, 0,
            window=self.inner_frame,
            anchor='nw'
        )
        
        # Bind events for scrolling
        self.inner_frame.bind('<Configure>', self._on_frame_configure)
        self.canvas.bind('<MouseWheel>', self._on_mousewheel)
        self.canvas.bind('<Button-4>', self._on_mousewheel)
        self.canvas.bind('<Button-5>', self._on_mousewheel)
        self.canvas.bind_class(self._bindtag, '<MouseWheel>', self._on_mousewheel)
        self.canvas.bind_class(self._bindtag, '<Button-4>', self._on_mousewheel)
        self.canvas.bind_class(self._bindtag, '<Button-5>', self._on_mousewheel)
        self.canvas.bind_class(self._bindtag, '<ButtonPress-1>', self._on_drag_start)
        self.canvas.bind_class(self._bindtag, '<B1-Motion>', self._on_drag_motion)
        self.canvas.bind_class(self._bindtag, '<ButtonRelease-1>', self._on_drag_release)
        self._bind_scroll_events(self.canvas)
        self._bind_scroll_events(self.inner_frame)
        
        # Bind window resize
        self.bind('<Configure>', self._on_canvas_configure)
    
    def _on_frame_configure(self, event=None):
        """Update scrollregion when inner frame changes size"""
        self.canvas.configure(scrollregion=self.canvas.bbox('all'))
        self._bind_scroll_events(self.inner_frame)
    
    def _on_canvas_configure(self, event=None):
        """Update inner frame width to match canvas width"""
        canvas_width = event.width if event else self.canvas.winfo_width()
        if canvas_width > 1:
            self.canvas.itemconfig(self.canvas_window, width=canvas_width)
    
    def _on_mousewheel(self, event):
        """Handle mouse wheel scrolling"""
        if self._event_from_native_scroll_widget(event):
            return None

        if not self._can_scroll():
            return 'break'

        if event.num == 5 or event.delta < 0:
            self.canvas.yview_scroll(3, 'units')
        elif event.num == 4 or event.delta > 0:
            self.canvas.yview_scroll(-3, 'units')
        return 'break'

    def _on_drag_start(self, event):
        """Start click-and-drag page scrolling from non-input areas."""
        if not self._can_scroll() or not self._is_drag_allowed(event.widget):
            return None

        self._drag_start_y = event.y_root
        self._drag_start_view = self.canvas.yview()[0]
        self._is_dragging = False
        return None

    def _on_drag_motion(self, event):
        """Scroll the canvas while dragging the page body."""
        if self._drag_start_y is None or self._drag_start_view is None:
            return None

        bbox = self.canvas.bbox('all')
        if not bbox:
            return 'break'

        content_height = max(1, bbox[3] - bbox[1])
        viewport_height = max(1, self.canvas.winfo_height())
        scrollable_height = max(1, content_height - viewport_height)
        delta_y = event.y_root - self._drag_start_y

        if abs(delta_y) > 2:
            self._is_dragging = True

        new_view = self._drag_start_view - (delta_y / scrollable_height)
        self.canvas.yview_moveto(max(0.0, min(1.0, new_view)))
        return 'break'

    def _on_drag_release(self, event):
        """Reset drag state after page scrolling."""
        was_dragging = self._is_dragging
        self._drag_start_y = None
        self._drag_start_view = None
        self._is_dragging = False
        return 'break' if was_dragging else None

    def _bind_scroll_events(self, widget):
        """Attach scroll bindings to current and future page-body widgets."""
        if isinstance(widget, ScrollableFrame) and widget is not self:
            return

        self._add_bindtag(widget)

        for child in widget.winfo_children():
            if isinstance(child, ScrollableFrame):
                continue
            self._bind_scroll_events(child)

    def _add_bindtag(self, widget):
        """Add this instance's bindtag without removing widget defaults."""
        bindtags = widget.bindtags()
        if self._bindtag in bindtags:
            return

        if 'all' in bindtags:
            all_index = bindtags.index('all')
            widget.bindtags(bindtags[:all_index] + (self._bindtag,) + bindtags[all_index:])
        else:
            widget.bindtags(bindtags + (self._bindtag,))

    def _can_scroll(self):
        """Return True when content is taller than the visible canvas."""
        bbox = self.canvas.bbox('all')
        if not bbox:
            return False
        return (bbox[3] - bbox[1]) > self.canvas.winfo_height()

    def _event_from_native_scroll_widget(self, event):
        """Let widgets with their own scrolling keep mouse wheel behavior."""
        widget = event.widget
        native_scroll_classes = (
            tk.Text,
            tk.Listbox,
            ttk.Treeview,
        )
        return isinstance(widget, native_scroll_classes)

    def _is_drag_allowed(self, widget):
        """Avoid treating normal control interactions as page dragging."""
        blocked_classes = (
            tk.Button,
            tk.Checkbutton,
            tk.Entry,
            tk.Listbox,
            tk.Radiobutton,
            tk.Scale,
            tk.Scrollbar,
            tk.Spinbox,
            tk.Text,
            ttk.Button,
            ttk.Checkbutton,
            ttk.Combobox,
            ttk.Entry,
            ttk.Radiobutton,
            ttk.Scale,
            ttk.Scrollbar,
            ttk.Spinbox,
            ttk.Treeview,
        )
        return not isinstance(widget, blocked_classes)
    
    def get_inner_frame(self):
        """Get the inner frame where content should be packed"""
        return self.inner_frame
