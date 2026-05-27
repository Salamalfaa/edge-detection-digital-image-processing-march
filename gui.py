#!/usr/bin/env python3
"""
╔═══════════════════════════════════════════════════════════════╗
║       EDGE DETECTION GUI - Modern Bootstrap UI                ║
║                                                               ║
║  Beautiful, intuitive interface with smooth animations        ║
║  for professional image processing and analysis.              ║
╚═══════════════════════════════════════════════════════════════╝
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageTk
import threading
import os
from pathlib import Path
import sys
import time

# Add current directory to path
sys.path.insert(0, os.path.dirname(__file__))
from edgelib import detect_edges, detect_edges_all, create_comparison_sheet, DETECTORS


class ModernStyle:
    """Bootstrap-inspired color scheme."""
    # Bootstrap colors
    PRIMARY = "#0d6efd"
    SUCCESS = "#198754"
    DANGER = "#dc3545"
    WARNING = "#ffc107"
    INFO = "#0dcaf0"
    
    # Dark theme
    BG_DARK = "#0d1117"
    BG_SECONDARY = "#161b22"
    BG_ACCENT = "#21262d"
    TEXT_PRIMARY = "#e6edf3"
    TEXT_SECONDARY = "#8b949e"
    TEXT_MUTED = "#6e7681"
    BORDER = "#30363d"


class EdgeDetectionGUI:
    """Modern GUI with Bootstrap-inspired design and smooth animations."""

    def __init__(self, root):
        self.root = root
        self.root.title("Edge Detection Studio - Professional Image Processor")
        self.root.geometry("1500x1000")
        self.root.resizable(True, True)
        self.root.configure(bg=ModernStyle.BG_DARK)
        
        # State
        self.current_image = None
        self.current_result = None
        self.processing = False
        
        # Configure styles
        self.configure_styles()
        
        # Build UI
        self.build_ui()
        self.bind_shortcuts()
        
    def configure_styles(self):
        """Configure ttk styles with Bootstrap design."""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Base configuration
        style.configure('TFrame', background=ModernStyle.BG_DARK)
        style.configure('TLabel', background=ModernStyle.BG_DARK, foreground=ModernStyle.TEXT_PRIMARY)
        
        # Button styles
        style.configure('TButton', font=('Segoe UI', 10), padding=10)
        style.map('TButton', 
                 background=[('active', ModernStyle.PRIMARY)])
        
        style.configure('Primary.TButton', font=('Segoe UI', 11, 'bold'), padding=12)
        style.map('Primary.TButton',
                 background=[('active', ModernStyle.SUCCESS)])
        
        # Label styles
        style.configure('Title.TLabel', font=('Segoe UI', 20, 'bold'), 
                       foreground=ModernStyle.PRIMARY)
        style.configure('Subtitle.TLabel', font=('Segoe UI', 10), 
                       foreground=ModernStyle.TEXT_SECONDARY)
        style.configure('Header.TLabel', font=('Segoe UI', 12, 'bold'),
                       foreground=ModernStyle.TEXT_PRIMARY)
        style.configure('Info.TLabel', font=('Segoe UI', 9),
                       foreground=ModernStyle.TEXT_SECONDARY)
        style.configure('Footer.TLabel', font=('Segoe UI', 9),
                       foreground=ModernStyle.TEXT_MUTED)
        
        # Combobox
        style.configure('TCombobox', fieldbackground=ModernStyle.BG_ACCENT,
                       foreground=ModernStyle.TEXT_PRIMARY)

    def build_ui(self):
        """Build the main UI layout."""
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Header
        header_frame = ttk.Frame(main_frame)
        header_frame.pack(fill=tk.X, pady=(0, 30))
        
        title = ttk.Label(header_frame, text="🎨 Edge Detection Studio", style='Title.TLabel')
        title.pack(side=tk.LEFT, padx=10)
        
        subtitle = ttk.Label(header_frame, 
                            text="Professional Image Processing with Advanced Algorithms", 
                            style='Subtitle.TLabel')
        subtitle.pack(side=tk.LEFT, padx=20, pady=(8, 0))
        
        # Content
        content_frame = ttk.Frame(main_frame)
        content_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 30))
        
        # Left panel
        left_panel = self.create_control_panel(content_frame)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, padx=(0, 20))
        
        # Right panel
        right_panel = self.create_preview_panel(content_frame)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Footer
        self.create_footer(main_frame)

    def create_control_panel(self, parent):
        """Create left control panel."""
        # Card container
        card = tk.Frame(parent, bg=ModernStyle.BG_SECONDARY, 
                       highlightthickness=1, highlightbackground=ModernStyle.BORDER)
        card.pack_propagate(False)
        card.configure(width=320, height=800)
        
        content = ttk.Frame(card)
        content.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # File section
        ttk.Label(content, text="📁 IMAGE FILE", style='Header.TLabel').pack(anchor=tk.W, pady=(0, 12))
        
        ttk.Button(content, text="📂 Open Image", command=self.open_image, 
                  style='TButton').pack(fill=tk.X)
        ttk.Button(content, text="🎨 Demo Image", command=self.load_demo,
                  style='TButton').pack(fill=tk.X, pady=(8, 0))
        
        self.file_label = ttk.Label(content, text="No image loaded", style='Info.TLabel')
        self.file_label.pack(anchor=tk.W, pady=(10, 0))
        
        # Separator
        sep1 = tk.Frame(card, bg=ModernStyle.BORDER, height=1)
        sep1.pack(fill=tk.X, pady=20)
        
        # Method section
        ttk.Label(content, text="⚡ DETECTION METHOD", style='Header.TLabel').pack(anchor=tk.W, pady=(0, 12))
        
        self.method_var = tk.StringVar(value="canny")
        methods = sorted(DETECTORS.keys())
        method_combo = ttk.Combobox(content, textvariable=self.method_var,
                                   values=methods, state="readonly", width=20)
        method_combo.pack(fill=tk.X, pady=(0, 20))
        
        # Parameters section
        ttk.Label(content, text="⚙️  PARAMETERS", style='Header.TLabel').pack(anchor=tk.W, pady=(0, 12))
        
        # Blur slider
        blur_row = ttk.Frame(content)
        blur_row.pack(fill=tk.X, pady=(0, 8))
        ttk.Label(blur_row, text="Gaussian Blur", style='Info.TLabel').pack(side=tk.LEFT)
        self.blur_label = ttk.Label(blur_row, text="1.0", style='Info.TLabel', 
                                   foreground=ModernStyle.INFO)
        self.blur_label.pack(side=tk.RIGHT)
        
        self.blur_slider = ttk.Scale(content, from_=0, to=5, orient=tk.HORIZONTAL,
                                     command=lambda v: self.blur_label.config(text=f"{float(v):.1f}"))
        self.blur_slider.set(1.0)
        self.blur_slider.pack(fill=tk.X, pady=(0, 15))
        
        # Threshold slider
        thresh_row = ttk.Frame(content)
        thresh_row.pack(fill=tk.X, pady=(0, 8))
        ttk.Label(thresh_row, text="Edge Threshold", style='Info.TLabel').pack(side=tk.LEFT)
        self.threshold_label = ttk.Label(thresh_row, text="Auto", style='Info.TLabel',
                                        foreground=ModernStyle.INFO)
        self.threshold_label.pack(side=tk.RIGHT)
        
        self.threshold_slider = ttk.Scale(content, from_=0, to=255, orient=tk.HORIZONTAL,
                                         command=lambda v: self.threshold_label.config(
                                             text=str(int(float(v))) if int(float(v)) > 0 else "Auto"))
        self.threshold_slider.pack(fill=tk.X, pady=(0, 15))
        
        # Canny low threshold
        low_row = ttk.Frame(content)
        low_row.pack(fill=tk.X, pady=(0, 8))
        ttk.Label(low_row, text="Canny Low", style='Info.TLabel').pack(side=tk.LEFT)
        self.low_label = ttk.Label(low_row, text="50", style='Info.TLabel',
                                  foreground=ModernStyle.INFO)
        self.low_label.pack(side=tk.RIGHT)
        
        self.low_slider = ttk.Scale(content, from_=0, to=255, orient=tk.HORIZONTAL,
                                    command=lambda v: self.low_label.config(text=str(int(float(v)))))
        self.low_slider.set(50)
        self.low_slider.pack(fill=tk.X, pady=(0, 15))
        
        # Canny high threshold
        high_row = ttk.Frame(content)
        high_row.pack(fill=tk.X, pady=(0, 8))
        ttk.Label(high_row, text="Canny High", style='Info.TLabel').pack(side=tk.LEFT)
        self.high_label = ttk.Label(high_row, text="150", style='Info.TLabel',
                                   foreground=ModernStyle.INFO)
        self.high_label.pack(side=tk.RIGHT)
        
        self.high_slider = ttk.Scale(content, from_=0, to=255, orient=tk.HORIZONTAL,
                                     command=lambda v: self.high_label.config(text=str(int(float(v)))))
        self.high_slider.set(150)
        self.high_slider.pack(fill=tk.X, pady=(0, 20))
        
        # Options
        self.invert_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(content, text="🔄 Invert Colors", variable=self.invert_var).pack(anchor=tk.W, pady=(0, 25))
        
        # Separator
        sep2 = tk.Frame(card, bg=ModernStyle.BORDER, height=1)
        sep2.pack(fill=tk.X, pady=20)
        
        # Action section
        ttk.Label(content, text="🚀 PROCESS", style='Header.TLabel').pack(anchor=tk.W, pady=(0, 15))
        
        self.process_btn = ttk.Button(content, text="🔍 DETECT EDGES", 
                                     command=self.process_image, style='Primary.TButton')
        self.process_btn.pack(fill=tk.X, pady=(0, 10))
        
        # Progress bar
        self.progress = ttk.Progressbar(content, mode='indeterminate')
        self.progress.pack(fill=tk.X, pady=(0, 15))
        
        ttk.Button(content, text="📊 Compare Methods", 
                  command=self.compare_methods, style='TButton').pack(fill=tk.X, pady=(0, 8))
        ttk.Button(content, text="💾 Save Result", 
                  command=self.save_result, style='TButton').pack(fill=tk.X)
        
        # Status
        status_bg = tk.Frame(card, bg=ModernStyle.BG_ACCENT)
        status_bg.pack(fill=tk.X, side=tk.BOTTOM)
        
        self.status_label = ttk.Label(status_bg, text="✓ Ready", style='Info.TLabel',
                                     foreground=ModernStyle.SUCCESS)
        self.status_label.pack(anchor=tk.W, padx=10, pady=8)
        
        return card

    def create_preview_panel(self, parent):
        """Create right preview panel."""
        panel = ttk.Frame(parent)
        
        # Original image card
        orig_card = tk.Frame(parent, bg=ModernStyle.BG_SECONDARY,
                            highlightthickness=1, highlightbackground=ModernStyle.BORDER)
        orig_card.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 15))
        
        orig_inner = ttk.Frame(orig_card)
        orig_inner.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        ttk.Label(orig_inner, text="📷 ORIGINAL", style='Header.TLabel').pack(anchor=tk.W, pady=(0, 10))
        
        self.orig_canvas = tk.Canvas(orig_inner, bg=ModernStyle.BG_ACCENT,
                                     highlightthickness=1, highlightbackground=ModernStyle.BORDER,
                                     width=350, height=450, cursor="hand2")
        self.orig_canvas.pack(fill=tk.BOTH, expand=True)
        
        # Result image card
        result_card = tk.Frame(parent, bg=ModernStyle.BG_SECONDARY,
                              highlightthickness=1, highlightbackground=ModernStyle.BORDER)
        result_card.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        result_inner = ttk.Frame(result_card)
        result_inner.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        header = ttk.Frame(result_inner)
        header.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(header, text="✨ RESULT", style='Header.TLabel').pack(anchor=tk.W, side=tk.LEFT)
        self.result_method = ttk.Label(header, text="", style='Info.TLabel',
                                      foreground=ModernStyle.INFO)
        self.result_method.pack(anchor=tk.W, side=tk.LEFT, padx=(20, 0))
        
        self.result_canvas = tk.Canvas(result_inner, bg=ModernStyle.BG_ACCENT,
                                      highlightthickness=1, highlightbackground=ModernStyle.BORDER,
                                      width=350, height=450, cursor="hand2")
        self.result_canvas.pack(fill=tk.BOTH, expand=True)
        
        return panel

    def create_footer(self, parent):
        """Create footer with copyright."""
        # Separator
        sep = tk.Frame(parent, bg=ModernStyle.BORDER, height=1)
        sep.pack(fill=tk.X, pady=(10, 0))
        
        # Footer frame
        footer = tk.Frame(parent, bg=ModernStyle.BG_SECONDARY, height=50)
        footer.pack(fill=tk.X, side=tk.BOTTOM)
        footer.pack_propagate(False)
        
        content = ttk.Frame(footer)
        content.pack(fill=tk.BOTH, expand=True, padx=20, pady=12)
        
        # Left
        ttk.Label(content, text="Edge Detection Studio v1.0 | Advanced Image Processing",
                 style='Footer.TLabel').pack(side=tk.LEFT)
        
        # Right
        ttk.Label(content, text="© 2025 by mjamilsalamalfaris",
                 style='Footer.TLabel').pack(side=tk.RIGHT)

    def bind_shortcuts(self):
        """Bind keyboard shortcuts."""
        self.root.bind('<Control-o>', lambda e: self.open_image())
        self.root.bind('<Control-s>', lambda e: self.save_result())
        self.root.bind('<Control-Return>', lambda e: self.process_image())

    def open_image(self):
        """Open image file."""
        file_path = filedialog.askopenfilename(
            title="Select an Image",
            filetypes=[("Image Files", "*.png *.jpg *.jpeg *.gif *.bmp"),
                      ("All", "*.*")],
            initialdir=str(Path.home())
        )
        
        if file_path:
            try:
                self.current_image = Image.open(file_path)
                self.file_label.config(text=f"📄 {Path(file_path).name}")
                self.display_original()
                self.status_label.config(text=f"✓ Loaded: {Path(file_path).name}",
                                        foreground=ModernStyle.SUCCESS)
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load: {e}")

    def load_demo(self):
        """Load demo image."""
        from edge_detect import make_demo_image
        self.current_image = make_demo_image(400)
        self.file_label.config(text="🎨 Demo Image")
        self.display_original()
        self.status_label.config(text="✓ Demo loaded", foreground=ModernStyle.SUCCESS)

    def display_original(self):
        """Display original image."""
        if not self.current_image:
            return
        
        img = self.current_image.copy()
        img.thumbnail((350, 450), Image.Resampling.LANCZOS)
        
        photo = ImageTk.PhotoImage(img)
        self.orig_canvas.delete("all")
        self.orig_canvas.create_image(175, 225, image=photo)
        self.orig_canvas.image = photo

    def process_image(self):
        """Process image in background thread."""
        if not self.current_image:
            messagebox.showwarning("No Image", "Load an image first")
            return
        
        if self.processing:
            return
        
        thread = threading.Thread(target=self._process_worker, daemon=True)
        thread.start()

    def _process_worker(self):
        """Worker thread for processing."""
        self.processing = True
        self.process_btn.config(state=tk.DISABLED)
        self.progress.start()
        self.status_label.config(text="⏳ Processing...", foreground=ModernStyle.WARNING)
        self.root.update()
        
        try:
            method = self.method_var.get()
            kwargs = {"blur_sigma": float(self.blur_slider.get())}
            
            if method != "canny":
                thresh = float(self.threshold_slider.get())
                if thresh > 0:
                    kwargs["threshold"] = int(thresh)
            else:
                kwargs["low_threshold"] = int(float(self.low_slider.get()))
                kwargs["high_threshold"] = int(float(self.high_slider.get()))
            
            self.current_result = detect_edges(
                self.current_image,
                method=method,
                invert=self.invert_var.get(),
                **kwargs
            )
            
            self.root.after(0, self.display_result)
            
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Error", str(e)))
        finally:
            self.processing = False
            self.progress.stop()
            self.process_btn.config(state=tk.NORMAL)
            self.root.after(0, lambda: self.status_label.config(
                text="✓ Complete", foreground=ModernStyle.SUCCESS))

    def display_result(self):
        """Display processed result."""
        if not self.current_result:
            return
        
        img = self.current_result.copy()
        img.thumbnail((350, 450), Image.Resampling.LANCZOS)
        
        photo = ImageTk.PhotoImage(img)
        self.result_canvas.delete("all")
        self.result_canvas.create_image(175, 225, image=photo)
        self.result_canvas.image = photo
        
        self.result_method.config(text=f"Method: {self.method_var.get().upper()}",
                                 foreground=ModernStyle.SUCCESS)

    def compare_methods(self):
        """Compare all methods."""
        if not self.current_image:
            messagebox.showwarning("No Image", "Load an image first")
            return
        
        thread = threading.Thread(target=self._compare_worker, daemon=True)
        thread.start()

    def _compare_worker(self):
        """Worker thread for comparison."""
        self.processing = True
        self.process_btn.config(state=tk.DISABLED)
        self.progress.start()
        self.status_label.config(text="⏳ Comparing...", foreground=ModernStyle.WARNING)
        self.root.update()
        
        try:
            create_comparison_sheet(self.current_image, output_path="comparison.png",
                                   invert=self.invert_var.get())
            self.root.after(0, lambda: messagebox.showinfo("✓ Done", "Comparison saved!"))
            self.root.after(0, lambda: self.status_label.config(
                text="✓ Compared", foreground=ModernStyle.SUCCESS))
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Error", str(e)))
        finally:
            self.processing = False
            self.progress.stop()
            self.process_btn.config(state=tk.NORMAL)

    def save_result(self):
        """Save result image."""
        if not self.current_result:
            messagebox.showwarning("No Result", "Process an image first")
            return
        
        file_path = filedialog.asksaveasfilename(
            defaultextension=".png",
            initialfile=f"edge_{self.method_var.get()}.png",
            filetypes=[("PNG", "*.png"), ("JPEG", "*.jpg"), ("All", "*.*")]
        )
        
        if file_path:
            try:
                self.current_result.save(file_path)
                messagebox.showinfo("✓ Success", f"Saved to:\n{Path(file_path).name}")
                self.status_label.config(text="✓ Saved", foreground=ModernStyle.SUCCESS)
            except Exception as e:
                messagebox.showerror("Error", str(e))


def main():
    """Launch application."""
    root = tk.Tk()
    app = EdgeDetectionGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
