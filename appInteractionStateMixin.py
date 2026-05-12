import tkinter as tk
from ui_helper_funcs import *
from asciiMapGrid import *
from appEditorCore import *

class InteractionStateMixin(AppEditorCore):     

    def on_gaussian_mu_changed(self, value):
        self.gaussian.mu.set(float(value))
        if self.gaussian.auto_apply.get():
            self.gaussian_fill()

    def on_gaussian_sigma_changed(self, value):
        self.gaussian.sigma.set(float(value))
        if self.gaussian.auto_apply.get():
            self.gaussian_fill()
    

    def on_brush_enabled_changed(self):
        enabled = self.brush_enabled_var.get()
        if enabled:
            self.select_tool("Brush")
        else:
            self.select_tool("Stamp")
        self.update_brush_summary()

    def on_brush_eraser_enabled(self):
        if (self.tools["Brush"]):
            self.tools["Brush"].eraser_mode = not (self.tools["Brush"].eraser_mode)

    def on_brush_ruler_change(self, value):
        self.brush.ruler_type = value

        if (self.brush.ruler_type == "No Ruler"):
            self.tools["Brush"].vertical_ruler_mode = False
            self.tools["Brush"].horizontal_ruler_mode = False
        elif (self.brush.ruler_type == "Vertical Ruler"):
            self.tools["Brush"].vertical_ruler_mode = True
            self.tools["Brush"].horizontal_ruler_mode = False
        elif (self.brush.ruler_type == "Horizontal Ruler"):
            self.tools["Brush"].horizontal_ruler_mode = True
            self.tools["Brush"].vertical_ruler_mode = False


    def on_brush_shape_changed(self, value):
        self.brush.shape = value
        self.rebuild_brush_dynamic_controls()
        self.update_brush_summary()

    def on_brush_char_entry_changed(self, _event=None):
        value = self.brush_char_var.get()
        if value == "":
            self.brush.char = "#"
            self.brush_char_var.set(self.brush.char)
        else:
            self.brush.char = value
            if value != self.brush.char:
                self.brush_char_var.set(self.brush.char)
        self.update_brush_summary()

    def on_radius_changed(self, value):
        self.brush.radius = int(float(value))
        self.update_brush_summary()

    def on_side_length_changed(self, value):
        self.brush.side_length = int(float(value))
        self.update_brush_summary()

    def process_gaussian_chars(self):
        #print("processing")
        self.gaussian.chars_use = self.gaussian.chars.get()

    
