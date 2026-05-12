import os
import tkinter as tk
from tkinter import ttk
from assetDiscovery import *
from ui_helper_funcs import *

# =========================
# ASSET PALETTE
# =========================

class AssetPalette:
    def __init__(self, parent, asset_dir, callback):
        self.asset_dir = asset_dir
        self.callback = callback
        self.selected_widget = None
        self.selected_preview = None

        self.frame = tk.Frame(parent)
        self.frame.pack(fill="both", expand=True)

        self.canvas = tk.Canvas(self.frame, highlightthickness=0)
        self.scrollbar = ttk.Scrollbar(
            self.frame,
            orient="vertical",
            command=self.canvas.yview
        )
        self.inner = tk.Frame(self.canvas)

        self.inner.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

        self.canvas.create_window((0, 0), window=self.inner, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")

        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)
        self.canvas.bind_all("<Button-4>", self._on_mousewheel)
        self.canvas.bind_all("<Button-5>", self._on_mousewheel)

        self.asset_cards = []
        self.load_assets()

    def _on_mousewheel(self, event):
        if event.num == 4:
            self.canvas.yview_scroll(-1, "units")
        elif event.num == 5:
            self.canvas.yview_scroll(1, "units")
        else:
            self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def clear_assets(self):
        for widget in self.inner.winfo_children():
            widget.destroy()
        self.asset_cards.clear()
        self.selected_widget = None
        self.selected_preview = None

    def load_assets(self):
        self.clear_assets()

        if not os.path.isdir(self.asset_dir):
            os.makedirs(self.asset_dir, exist_ok=True)

        files = find_asset_files(self.asset_dir)

        for path in files:
            try:
                asset = AsciiAsset(path, self.asset_dir)
                self._add_asset_widget(asset)
            except Exception as e:
                print(f"Skipping {path}: {e}")

    def _add_asset_widget(self, asset):
        outer = tk.Frame(self.inner, bd=1, relief="solid", padx=4, pady=4, bg="white")
        outer.pack(fill="x", padx=4, pady=4)

        

        title=create_tkLabel(master=outer,text_=asset.rel_path,anchor_="w",justify_="left",bg_="light grey",font_=("Arial", 9, "bold"))
        preview=create_tkLabel(master=outer,text_=asset.preview_text(max_lines=6, max_cols=28),justify_="left",
                               anchor_="w",bg_="#fafafa",font_=("DejaVu Sans Mono", 9),pady_=(4, 0))
        
        def on_select(_event=None):
            if self.selected_widget is not None:
                self.selected_widget.configure(bg="light grey")
                for child in self.selected_widget.winfo_children():
                    if isinstance(child, tk.Label):
                        child.configure(bg="light grey")
                if self.selected_preview is not None:
                    self.selected_preview.configure(bg="#fafafa")

            outer.configure(bg="#dbeafe")
            title.configure(bg="#dbeafe")
            preview.configure(bg="#eef6ff")

            self.selected_widget = outer
            self.selected_preview = preview
            self.callback(asset)

        for widget in (outer, title, preview):
            widget.bind("<Button-1>", on_select)

        self.asset_cards.append((outer, asset))
