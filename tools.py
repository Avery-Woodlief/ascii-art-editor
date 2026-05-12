from baseClasses import *

# CURSOR ICONS FOR MAC

'''
arrow
crosshair
ibeam
xterm
hand
pointinghand
openhand
closedhand
fleur
watch
plus
'''

# CURSOR ICONS FOR LINUX/X11

'''
arrow
based_arrow_down
based_arrow_up
boat
bogosity
bottom_left_corner
bottom_right_corner
bottom_side
bottom_tee
box_spiral
center_ptr
circle
clock
coffee_mug
cross
cross_reverse
crosshair
diamond_cross
dot
dotbox
double_arrow
draft_large
draft_small
draped_box
exchange
fleur
gobbler
gumby
hand1
hand2
heart
icon
iron_cross
left_ptr
left_side
left_tee
leftbutton
ll_angle
lr_angle
man
middlebutton
mouse
pencil
pirate
plus
question_arrow
right_ptr
right_side
right_tee
rightbutton
rtl_logo
sailboat
sb_down_arrow
sb_h_double_arrow
sb_left_arrow
sb_right_arrow
sb_up_arrow
sb_v_double_arrow
shuttle
sizing
spider
spraycan
star
target
tcross
top_left_arrow
top_left_corner
top_right_corner
top_side
top_tee
trek
ul_angle
umbrella
ur_angle
watch
xterm
X_cursor
none
'''

# =========================
# TOOLS
# =========================

class LassoTool(EditorTool):
    name = "Lasso"
    def __init__(self):
        self.bounded_region_xy = []
        self.bounded_region_cells = []
        self.min_row = -1
        self.max_row = -1

        self.min_col = -1
        self.max_col = -1

    def get_cell_bounds(self):
        rows = []
        cols = []

        for r,c in self.bounded_region_cells:
            rows.append(r)
            cols.append(c)

        self.min_row = min(rows)
        self.max_row = max(rows)

        self.min_col = min(cols)
        self.max_col = max(cols)

        #print(f"rows: {min_row} to {max_row}\ncols: {min_col} to {max_col}")

    '''
    If cell.col >= min_col and cell.col <= max_col and cell.row >= min_row and cell.row <= max_row
     cell is in the region
    '''
        

    def on_select(self, app):
        app.grid.hide_ghost()
        app.grid.canvas.config(cursor="pencil")

    def on_deselect(self, app):
        app.grid.clear_brush_ghost()
        app.grid.canvas.config(cursor="arrow")

    def on_mouse_down(self, app, e):
        self.bounded_region_xy.append((e.x, e.y))
        cell_r,cell_c=app.grid.xy_to_cell(e.x, e.y)
        app.grid.set(cell_r, cell_c, "+")

    def on_mouse_drag(self, app, e):
        self.bounded_region_xy.append((e.x, e.y))
        cell_r,cell_c=app.grid.xy_to_cell(e.x, e.y)
        app.grid.set(cell_r, cell_c, "+")

    def on_mouse_up(self, app, e):
        cell_r,cell_c=app.grid.xy_to_cell(e.x, e.y)
        app.grid.set(cell_r, cell_c, "+")
        self.bounded_region_xy.append((e.x, e.y))
        for point in self.bounded_region_xy:
            self.bounded_region_cells.append(app.grid.xy_to_cell(point[0], point[1]))
        self.get_cell_bounds()
        app.grid.paint_region(self.min_row, self.max_row, self.min_col, self.max_col, "*")
        self.bounded_region_xy = []
        self.bounded_region_cells = []
        app.select_tool("Grab")

    def on_mouse_move(self, app, e):
        pass

    def on_mouse_leave(self, app, e):
        pass



class GrabTool(EditorTool):
    name = "Grab"
    def __init__(self):
        pass

    def on_select(self, app):
        app.grid.hide_ghost()
        app.grid.canvas.config(cursor="hand1")

    def on_deselect(self, app):
        app.grid.clear_brush_ghost()
        app.grid.canvas.config(cursor="arrow")

    def on_mouse_down(self, app, e):
        app.grid.canvas.scan_mark(e.x, e.y)

    def on_mouse_drag(self, app, e):
        app.grid.canvas.scan_dragto(e.x, e.y, gain=1)

    def on_mouse_up(self, app, e):
        pass

    def on_mouse_move(self, app, e):
        pass

    def on_mouse_leave(self, app, e):
        pass

class ScrambleTool(EditorTool):
    name = "Scramble"
    def __init__(self):
        self.ghost_char = "*"

    def draw_ghost(self, app, r, c):
        if app.brush.shape == "Circle":
            app.grid.show_circle_ghost(r, c, app.brush.radius, self.ghost_char)
        else:
            app.grid.show_square_ghost(r, c, app.brush.side_length, self.ghost_char)

    def on_select(self, app):
        self.last_signature = None
        app.grid.hide_ghost()
        app.grid.canvas.config(cursor="exchange")

    def on_deselect(self, app):
        app.grid.clear_brush_ghost()
        app.grid.canvas.config(cursor="arrow")

    def on_mouse_move(self, app, e):
        r, c = app.grid.xy_to_cell(e.x, e.y)
        self.draw_ghost(app, r, c)

    def on_mouse_down(self, app, e):
        self.scramble(app, e)

    def on_mouse_drag(self, app, e):
        self.scramble(app, e)

    def on_mouse_leave(self, app, e):
        app.grid.clear_brush_ghost()

    def scramble(self, app, e):
        r, c = app.grid.xy_to_cell(e.x, e.y)
        self.draw_ghost(app, r, c)
        signature = (app.brush.shape, r, c, app.brush.radius, app.brush.side_length)

        if signature == self.last_signature:
            return
        self.last_signature = signature

        if app.brush.shape == "Circle":
            cells = app.grid.get_circle_cells(r, c, app.brush.radius)
        else:
            cells = app.grid.get_square_cells(r, c, app.brush.side_length)

        app.grid.scramble_cells(cells)

class BrushTool(EditorTool):
    name = "Brush"

    def __init__(self):
        self.eraser_mode = False
        self.eraser_char = "?"
        self.vertical_ruler_mode = False
        self.horizontal_ruler_mode = False
        self.vertical_ruler_column = -1
        self.horizontal_ruler_row = -1

    def on_select(self, app):
        app.grid.hide_ghost()
        app.grid.canvas.configure(cursor="spraycan")

    def on_deselect(self, app):
        app.grid.clear_brush_ghost()
        app.grid.canvas.config(cursor="arrow")

    def on_mouse_move(self, app, e):
        r, c = app.grid.xy_to_cell(e.x, e.y)
        
        if (self.eraser_mode):
            if app.brush.shape == "Circle":
                app.grid.show_circle_ghost(r, c, app.brush.radius, self.eraser_char)
            else:
                app.grid.show_square_ghost(r, c, app.brush.side_length, self.eraser_char)
        else:
            if app.brush.shape == "Circle":
                app.grid.show_circle_ghost(r, c, app.brush.radius, app.brush.char)
            else:
                app.grid.show_square_ghost(r, c, app.brush.side_length, app.brush.char)

        #if (self.vertical_ruler_mode):
            #app.grid.show_vertical_ruler_ghost(r, c)

    def on_mouse_down(self, app, e):
        r, c = app.grid.xy_to_cell(e.x, e.y)
        self.vertical_ruler_column = c
        self.horizontal_ruler_row = r
        self.paint(app, e)

    def on_mouse_drag(self, app, e):
        self.paint(app, e)

    def on_mouse_leave(self, app, e):
        app.grid.clear_brush_ghost()

    def paint(self, app, e):
        
        r, c = app.grid.xy_to_cell(e.x, e.y)
        if (self.vertical_ruler_mode):
            c = self.vertical_ruler_column
        if (self.horizontal_ruler_mode):
            r = self.horizontal_ruler_row
        if (self.eraser_mode):
            if app.brush.shape == "Circle":
                app.grid.show_circle_ghost(r, c, app.brush.radius, self.eraser_char)
                app.grid.paint_circle(r, c, app.brush.radius, " ")
            else:
                app.grid.show_square_ghost(r, c, app.brush.side_length, self.eraser_char)
                app.grid.paint_square(r, c, app.brush.side_length, " ")
        else:
            if app.brush.shape == "Circle":
                app.grid.show_circle_ghost(r, c, app.brush.radius, app.brush.char)
                app.grid.paint_circle(r, c, app.brush.radius, app.brush.char)
            else:
                app.grid.show_square_ghost(r, c, app.brush.side_length, app.brush.char)
                app.grid.paint_square(r, c, app.brush.side_length, app.brush.char)
                


class StampTool(EditorTool):
    name = "Stamp"

    def on_select(self, app):
        app.grid.hide_ghost()
        app.grid.canvas.config(cursor="box_spiral")

    def on_deselect(self, app):
        app.grid.hide_ghost()
        app.grid.canvas.config(cursor="arrow")

    def on_mouse_move(self, app, e):
        if app.selected_asset is None:
            app.grid.hide_ghost()
            return
        r, c = app.grid.xy_to_cell(e.x, e.y)
        app.grid.show_ghost(app.selected_asset.lines, r, c)

    def on_mouse_down(self, app, e):
        self.stamp(app, e)

    def on_mouse_drag(self, app, e):
        self.stamp(app, e)

    def on_mouse_leave(self, app, e):
        app.grid.hide_ghost()

    def stamp(self, app, e):
        if app.selected_asset is None:
            return
        r, c = app.grid.xy_to_cell(e.x, e.y)
        app.grid.place_asset(app.selected_asset.lines, r, c)

