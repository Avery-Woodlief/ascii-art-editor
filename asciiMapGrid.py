import math
import random
import tkinter as tk
from tkinter import filedialog, messagebox, ttk, font
import tkinter.font as tkfont

# TODO optimize

# =========================
# GRID
# =========================


class Cell:

    def __init__(self):

        
        self.font_family = tk.StringVar(value="DejaVu Sans Mono")
        self.font_size = tk.IntVar(value=12)
        self.font = tkfont.Font(family=self.font_family, size=self.font_size.get())
        self.H = self.font.measure("M")
        #self.V = self.font.metrics("linespace")
        self.V = self.font.measure("M")
        

 # GRID VARIABLES

class AsciiMapGridEditorCore:

    def __init__(self, parent, rows=50, cols=140):

        self.rows = rows
        self.cols = cols

        self.font_family = tk.StringVar(value="DejaVu Sans Mono")
        self.font_size = tk.IntVar(value=12)
        self.font = tkfont.Font(family=self.font_family, size=self.font_size.get())

        self.cell = Cell()

        self.outer = tk.Frame(parent)
        self.outer.pack(fill="both", expand=True)

        self.h_scroll = tk.Scrollbar(self.outer, orient="horizontal")
        self.v_scroll = tk.Scrollbar(self.outer, orient="vertical")

        self.canvas = tk.Canvas(
            self.outer,
            bg="white",
            xscrollcommand=self.h_scroll.set,
            yscrollcommand=self.v_scroll.set,
            highlightthickness=1,
            highlightbackground="#888"
        )

        self.h_scroll.config(command=self.canvas.xview)
        self.v_scroll.config(command=self.canvas.yview)

        self.canvas.grid(row=0, column=0, sticky="nsew")
        self.v_scroll.grid(row=0, column=1, sticky="ns")
        self.h_scroll.grid(row=1, column=0, sticky="ew")

        self.outer.grid_rowconfigure(0, weight=1)
        self.outer.grid_columnconfigure(0, weight=1)

        self.data = [[" "] * cols for _ in range(rows)]
        self.ids = []
        
        for r in range(rows):
            row_ids = []
            for c in range(cols):
                item_id = self.canvas.create_text(
                    c * self.cell.H,
                    r * self.cell.V,
                    text=" ",
                    anchor="nw",
                    font=self.font,
                    fill="black"
                )
                row_ids.append(item_id)
            self.ids.append(row_ids)
        

        self.gridline_ids = []
        self.ghost_ids = []
        self.brush_ghost_ids = []

 # GRID GHOST FUNCIONS

class AsciiGhostMixin(AsciiMapGridEditorCore):

    def hide_ghost(self):
        for item_id in self.ghost_ids:
            self.canvas.delete(item_id)
        self.ghost_ids.clear()

    def show_ghost(self, asset_lines, r, c):
        self.hide_ghost()

        for i, row in enumerate(asset_lines):
            for j, ch in enumerate(row):
                if ch != " ":
                    self.ghost_ids.append(
                        self.canvas.create_text(
                            (c + j) * self.cell.H,
                            (r + i) * self.cell.V,
                            text=ch,
                            fill="gray",
                            anchor="nw",
                            font=self.font
                        )
                    )

    
    def clear_brush_ghost(self):
        for item_id in self.brush_ghost_ids:
            self.canvas.delete(item_id)
        self.brush_ghost_ids.clear()

    def show_circle_ghost(self, r, c, rad, ch):
        self.clear_brush_ghost()
        for i in range(r - rad, r + rad + 1):
            for j in range(c - rad, c + rad + 1):
                if (i - r) ** 2 + (j - c) ** 2 <= rad ** 2:
                    if 0 <= i < self.rows and 0 <= j < self.cols:
                        self.brush_ghost_ids.append(
                            self.canvas.create_text(
                                j * self.cell.H,
                                i * self.cell.V,
                                text=ch,
                                fill="blue",
                                anchor="nw",
                                font=self.font
                            )
                        )

    def show_square_ghost(self, r, c, side_length, ch):
        self.clear_brush_ghost()
        side = side_length
        for i in range(side):
            for j in range(side):
                rr = r + i
                cc = c + j
                if 0 <= rr < self.rows and 0 <= cc < self.cols:
                    self.brush_ghost_ids.append(
                        self.canvas.create_text(
                            cc * self.cell.H,
                            rr * self.cell.V,
                            text=ch,
                            fill="blue",
                            anchor="nw",
                            font=self.font
                        )
                    )

 # GRID PAINT FUNCTIONS

class AsciiPainterMixin(AsciiMapGridEditorCore):

    def set(self, r, c, ch):
        if 0 <= r < self.rows and 0 <= c < self.cols:
            self.data[r][c] = ch
            self.canvas.itemconfig(self.ids[r][c], text=ch, fill="black") # TODO change color of text here

    def paint_region(self, min_row, max_row, min_col, max_col, ch):
        for r in range(0, self.rows):
            for c in range(0, self.cols):
                if (((r > min_row) and (r < max_row)) and ((c > min_col) and (c < max_col))):
                    self.set(r, c, ch)
                    '''
                    self.canvas.create_text(
                                c * self.cell.H,
                                r * self.cell.V,
                                text=ch,
                                fill="blue",
                                anchor="nw",
                                font=self.font
                            )
                    '''

    def scramble_cells(self, cells):
        chars = [self.data[r][c] for r, c in cells]
        random.shuffle(chars)
        for (r, c), ch in zip(cells, chars):
            self.set(r, c, ch)

    def clear(self):
        for r in range(self.rows):
            for c in range(self.cols):
                self.set(r, c, " ")

    def place_asset(self, asset_lines, r, c):
        for i, line in enumerate(asset_lines):
            for j, ch in enumerate(line):
                if ch != " ":
                    self.set(r + i, c + j, ch)

    def draw_gridlines(self, color="#e6e6e6"): #e6e6e6 = #230 230 230
        for item_id in self.gridline_ids:
            self.canvas.delete(item_id)
        self.gridline_ids.clear()

        width = self.cols * self.cell.H
        height = self.rows * self.cell.V

        for c in range(self.cols + 1):
            x = c * self.cell.H
            self.gridline_ids.append(
                self.canvas.create_line(x, 0, x, height, fill=color)
            )

        for r in range(self.rows + 1):
            y = r * self.cell.V
            self.gridline_ids.append(
                self.canvas.create_line(0, y, width, y, fill=color)
            )

        for item_id in self.gridline_ids:
            self.canvas.tag_lower(item_id)

    def paint_circle(self, r, c, rad, ch):
        for i in range(r - rad, r + rad + 1):
            for j in range(c - rad, c + rad + 1):
                if (i - r) ** 2 + (j - c) ** 2 <= rad ** 2:
                    self.set(i, j, ch)

    def paint_square(self, r, c, side_length, ch):
        side = side_length
        for i in range(side):
            for j in range(side):
                self.set(r + i, c + j, ch)


 # GRID CHANGING FUNCTIONS

class AsciiDynamicsMixin(AsciiMapGridEditorCore):

    def resize_canvas(self):
        width = self.cols * self.cell.H
        height = self.rows * self.cell.V
        self.canvas.config(scrollregion=(0, 0, width, height))

    def redraw_all(self):
        #cell.H = self.font.measure("M")
        #cell.V = self.font.metrics("linespace")

        for r in range(self.rows):
            for c in range(self.cols):
                self.canvas.coords(self.ids[r][c], c * self.cell.H, r * self.cell.V)
                self.canvas.itemconfig(self.ids[r][c], font=self.font)

        self.resize_canvas()
        self.draw_gridlines()
        self.hide_ghost()
        self.clear_brush_ghost()

    def set_font_family(self, family):
        self.font_family.set(family)
        self.font.configure(family=family)
        self.redraw_all()

    def set_font_size(self, size):
        self.font_size.set(max(1, int(size)))
        self.font.configure(size=self.font_size.get())
        self.redraw_all()


 # GRID, GETTING CELL FUNCTIONS


class AsciiCellGetters(AsciiMapGridEditorCore):

    def xy_to_cell(self, x, y):
        canvas_x = self.canvas.canvasx(x)
        canvas_y = self.canvas.canvasy(y)
        return int(canvas_y // self.cell.V), int(canvas_x // self.cell.H)

    def get_circle_cells(self, r, c, rad):
        cells = []
        for i in range(r-rad, r+rad+1):
            for j in range(c-rad, c+rad+1):
                if 0 <= i < self.rows and 0 <= j < self.cols:
                    if (i-r)**2 + (j-c)**2 <= rad**2:
                        cells.append((i, j))
        return cells

    def get_square_cells(self, r, c, area):
        cells = []
        side = max(1, int(math.sqrt(area)))
        for i in range(side):
            for j in range(side):
                rr = r + i
                cc = c + j
                if 0 <= rr < self.rows and 0 <= cc < self.cols:
                    cells.append((rr, cc))
        return cells




class AsciiMapGrid(AsciiPainterMixin, AsciiGhostMixin, AsciiDynamicsMixin, AsciiCellGetters):
    def __init__(self, parent, rows=50, cols=140):
        super().__init__(parent, rows, cols)

        self.resize_canvas()
        self.draw_gridlines()



    

