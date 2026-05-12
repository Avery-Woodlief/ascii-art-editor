import tkinter as tk
from asciiMapGrid import *
from assetPalette import *

class BrushConfig:

    def __init__(self):
        self.ruler_type = "No Ruler"
        self.shape = "Circle"
        self.radius = 0
        self.side_length = 2
        self.char = "█"

class GaussianConfig:

    def __init__(self):
        self.auto_apply = tk.BooleanVar(value=False)
        self.mu = tk.DoubleVar(value=3.0)
        self.sigma = tk.DoubleVar(value=1.4)
        self.chars = None
        self.chars_use = ["0","1"]

class AppEditorCore:

    def __init__(self, root):
        self.root = root
        self.icon = tk.PhotoImage(file="icon.png")
        self.root.iconphoto(True, self.icon)

        self.root.title("ASCII Asset Editor")
        self.root.geometry("1400x800")

        self.main = tk.Frame(root)
        self.main.pack(fill="both", expand=True)

        self.left = tk.Frame(self.main, width=360)
        self.left.pack(side="left", fill="y")
        self.left.pack_propagate(False)

        self.right = tk.Frame(self.main)
        self.right.pack(side="right", fill="both", expand=True)

        self.grid = AsciiMapGrid(self.right) # 13 rows, 23 cols translates to 253x260 pixels on screen, 1 row = 19.461538462 pixels, 1 col = 11.304347826 pixels

        self.brush_window = None
        self.Gaussian_window = None

        self.commands = {}

        # VARS GAUSSIAN USAGE

        self.gaussian = GaussianConfig()

        

        self.selected_asset = None

        self.tools = {}
        self.current_tool = None

        # VARS FOR THE BRUSH TOOL

        self.brush = BrushConfig()

        self.selected_font = self.grid.font_family
        self.selected_font_size = self.grid.font_size

        self.palette = None
