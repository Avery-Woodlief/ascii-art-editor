from appEditorCore import *
from ui_helper_funcs import *
from assetPalette import *

class WindowMixin(AppEditorCore):

    # ===== OPEN GAUSSIAN SETTINGS WINDOW =====

    def open_Gaussian_settings(self):
        if (self.Gaussian_window is not None) and (self.Gaussian_window.winfo_exists()):
            self.Gaussian_window.deiconify()
            self.Gaussian_window.lift()
            self.Gaussian_window.focus_force()
            return
        self.Gaussian_window = create_tkWindow(self.root,"Gaussian Settings","360x420",True,True,self.root,
                                               "WM_DELETE_WINDOW", self.close_Gaussian_settings)

        container = tk.Frame(self.Gaussian_window, padx=10, pady=10)
        container.pack(fill="both", expand=True)

        # AUTO APPLY GAUSSIAN FILL CHECKBOX
        create_tkCheckbutton(container, "Auto Apply Gaussian Fill", self.gaussian.auto_apply, None, 2)

        # GAUSSIAN MU SLIDER
        create_tkLabel(container, "Gaussian μ (mean index)")
        self.mu_slider = create_tkScale(container, 0.0, 7.0, 0.1, "horizontal", lambda v: self.on_gaussian_mu_changed(v), self.gaussian.mu.get(), 3.0, 2)

        # GAUSSIAN SIGMA SLIDER
        create_tkLabel(container, "Gaussian σ (spread)")
        self.sigma_slider = create_tkScale(container, 0.1, 4.0, 0.1, "horizontal", lambda v: self.on_gaussian_sigma_changed(v),
        self.gaussian.sigma.get(), 1.4, 2)

        create_tkLabel(container, "Enter characters (ex: \"#$' 2343\\/?\"):").pack()
        self.gaussian.chars = tk.Entry(container, width=40)
        self.gaussian.chars.pack()
        string = ""
        for i in self.gaussian.chars_use:
            string += str(i)
        self.gaussian.chars.insert(0, string) # saves previously user-inputed chars after window is closed
        create_tkButton(self, container, "Submit", "Gaussian Chars", 2) # WAIT TILL USER DONE VERSION
        #self.gaussian.chars.bind("<KeyRelease>", lambda e: self.process_gaussian.chars()) # LIVE VERSION

    # ===== OPEN BRUSH SETTINGS COMMAND EXECUTABLE =====

    def open_brush_settings(self):
        if self.brush_window is not None and self.brush_window.winfo_exists():
            self.brush_window.deiconify()
            self.brush_window.lift()
            self.brush_window.focus_force()
            return

        self.brush_window = create_tkWindow(self.root,"Brush Settings","360x420",True,True,self.root,
                                            "WM_DELETE_WINDOW",self.close_brush_settings)

        container = tk.Frame(self.brush_window, padx=10, pady=10)
        container.pack(fill="both", expand=True)


        self.brush_enabled_var = tk.BooleanVar(value=(self.current_tool is not None and self.current_tool.name == "Brush"))

        # =================
        # BRUSH CHECK BOXES
        # =================

            # ENABLE BRUSH PAINTING
        create_tkCheckbutton(container, "Enable Brush Painting", self.brush_enabled_var, self.on_brush_enabled_changed, (0, 8))

            # ERASER
        create_tkCheckbutton(container, "Set Brush to Eraser Mode", self.tools["Brush"].eraser_mode, self.on_brush_eraser_enabled, (0, 16))

        # =====================
        # END BRUSH CHECK BOXES
        # =====================

        # --------------------------------------------------------------------------------------------------------


        # =======================
        # BRUSH DROPDOWN SUBMENUS
        # =======================
        
            # RULER MENU
        ruler_options = ["No Ruler","Vertical Ruler","Horizontal Ruler"]
        create_tkOptionMenu(container, self.brush.ruler_type, "Ruler", ruler_options, self.on_brush_ruler_change)

            # SHAPE MENU
        brush_shape_options = ["Circle", "Square"]
        create_tkOptionMenu(container, self.brush.shape, "Shape", brush_shape_options, self.on_brush_shape_changed)

        # ===========================
        # END BRUSH DROPDOWN SUBMENUS
        # ===========================

        # --------------------------------------------------------------------------------------------------------

        # =======================
        # ADVANCED VIEW FOR BRUSH
        # =======================

        self.brush_dynamic_frame = tk.Frame(container)
        self.brush_dynamic_frame.pack(fill="x", pady=(0, 10))

        create_tkLabel(container, "Character")

        self.brush_char_var = tk.StringVar(value=self.brush.char)
        entry = tk.Entry(container, textvariable=self.brush_char_var)
        entry.pack(fill="x")
        entry.bind("<KeyRelease>", self.on_brush_char_entry_changed)
        entry.bind("<FocusOut>", self.on_brush_char_entry_changed)

        

        create_tkLabel(container, text_="Enter exactly one character. Use a single space for blank.", fg_="#555", wraplength_=320)

        self.brush_summary_label = create_tkLabel(container,wraplength_=320)
        self.rebuild_brush_dynamic_controls()
        self.update_brush_summary()

        # ===========================
        # END ADVANCED VIEW FOR BRUSH
        # ===========================

        # --------------------------------------------------------------------------------------------------------

    def close_Gaussian_settings(self):
        if self.Gaussian_window is not None and self.Gaussian_window.winfo_exists():
            self.Gaussian_window.destroy()
        self.Gaussian_window = None

    def close_brush_settings(self):
        if self.brush_window is not None and self.brush_window.winfo_exists():
            self.brush_window.destroy()
        self.brush_window = None

    def rebuild_brush_dynamic_controls(self):
        for child in self.brush_dynamic_frame.winfo_children():
            child.destroy()

        if self.brush.shape == "Circle":
            create_tkLabel(master=self.brush_dynamic_frame, text_="Radius")
            self.radius_slider = create_tkScale(master=self.brush_dynamic_frame, min_=0, max_=(min(self.grid.rows, self.grid.cols) - 1),
                                                recall=self.on_radius_changed, default_value=self.brush.radius)
        else:
            create_tkLabel(master=self.brush_dynamic_frame, text_="Side Length")
            self.side_length_slider = create_tkScale(master=self.brush_dynamic_frame, min_=1, max_=min(self.grid.rows, self.grid.cols) * 2,
                                              recall=self.on_side_length_changed, default_value=self.brush.side_length)

    def update_brush_summary(self):
        if self.brush_window is None or not self.brush_window.winfo_exists():
            return

        enabled = "On" if self.current_tool and self.current_tool.name == "Brush" else "Off"

        if self.brush.shape == "Circle":
            details = f"Shape: Circle\nRadius: {self.brush.radius}"
        else:
            side = self.brush.side_length
            details = f"Shape: Square\nArea: {self.brush.side_length**2}\nSide length used: {side}"

        ch_display = "[space]" if self.brush.char == " " else self.brush.char

        self.brush_summary_label.config(
            text=f"Brush enabled: {enabled}\n{details}\nCharacter: {ch_display}\n"
        )

    def build_left_panel(self):

        controls = tk.Frame(self.left)
        controls.pack(fill="x", padx=6, pady=4)

        # CLEAR MAP BUTTON
        create_tkButton(self, controls, "Clear Map", "Clear", 2)

        
        self.selected_font_label_var = tk.StringVar(value=f"Selected Font:\n\t{self.selected_font.get()}\nFont Size: {self.selected_font_size.get()}")
        tk.Label(controls, textvariable=self.selected_font_label_var, anchor="w", justify="left").pack(fill="x")

        self.selected_font.trace_add(
            "write",
            lambda *_: self.selected_font_label_var.set(
                f"Selected Font:\n\t{self.selected_font.get()}\nFont Size: {self.selected_font_size.get()}"
            )
        )

        self.selected_font_size.trace_add(
            "write",
            lambda *_: self.selected_font_label_var.set(
                f"Selected Font:\n\t{self.selected_font.get()}\nFont Size: {self.selected_font_size.get()}"
            )
        )

        # APPLY GAUSSIAN FILL BUTTON
        create_tkButton(self, controls, "Apply Gaussian Fill", "Gaussian", 4)

        # RELOAD ASSETS BUTTON
        create_tkButton(self, controls, "Reload Assets", "Reload Assets", 2)

        # ASSETS LABEL
        create_tkLabel(self.left, "Assets", ("Arial", 12, "bold"), padx_=6, pady_=6)

        self.palette = AssetPalette(self.left, "assets", self.select_asset)

    def build_toolbar_menu(self):

        menubar = tk.Menu(self.root)

        file_m = tk.Menu(menubar, tearoff=0)
        file_m.add_command(label="Export as txt", command=lambda: self.run_command("Export"))
        file_m.add_command(label="Export as png", command=lambda: self.run_command("Export PNG"))
        file_m.add_command(label="Reload Assets", command=lambda: self.run_command("Reload Assets"))

        style_m = tk.Menu(menubar, tearoff=0)
        fonts_m = tk.Menu(style_m, tearoff=0)


        priority_fonts = [
            "Arial", "Helvetica", "Times New Roman", "Courier New",
            "Verdana", "Tahoma", "Trebuchet MS",
            "DejaVu Sans", "DejaVu Serif", "DejaVu Sans Mono",
            "Liberation Sans", "Liberation Serif", "Liberation Mono",
            "Ubuntu", "Cantarell", "Noto Sans", "Noto Serif",
            "Fira Code", "Roboto", "Open Sans"
        ]

        available = set(tkfont.families())
        preferred_fonts = priority_fonts



        font_choices = [f for f in preferred_fonts if f in available]

        for family in font_choices:
            fonts_m.add_command(
                label=family,
                command=lambda f=family: self.grid.set_font_family(f)
            )

        style_m.add_cascade(label="Fonts", menu=fonts_m)


        style_m.add_separator()
        style_m.add_command(label="Increase Font Size", command=lambda: self.grid.set_font_size(self.selected_font_size.get() + 1))
        style_m.add_command(label="Decrease Font Size", command=lambda: self.grid.set_font_size(self.selected_font_size.get() - 1))
        style_m.add_command(label="Reset Font Size", command=lambda: self.grid.set_font_size(12))

        brush_m = tk.Menu(menubar, tearoff=0)
        brush_m.add_command(label="Settings", command=lambda: self.run_command("Brush Settings"))

        tools_m = tk.Menu(menubar, tearoff=0)
        tools_m.add_command(label="Stamp", command=lambda: self.select_tool("Stamp"))
        tools_m.add_command(label="Brush", command=lambda: self.select_tool("Brush"))
        tools_m.add_command(label="Scramble", command=lambda: self.select_tool("Scramble"))
        tools_m.add_command(label="Grab", command=lambda: self.select_tool("Grab"))
        tools_m.add_command(label="Lasso", command=lambda: self.select_tool("Lasso"))


        math_m = tk.Menu(menubar, tearoff=0)
        math_m.add_command(label="Gaussian Settings", command=lambda: self.run_command("Gaussian Settings"))

        menubar.add_cascade(label="File", menu=file_m)
        menubar.add_cascade(label="Style", menu=style_m)
        menubar.add_cascade(label="Brush", menu=brush_m)
        menubar.add_cascade(label="Tools", menu=tools_m)
        menubar.add_cascade(label="Math", menu=math_m)

        self.root.config(menu=menubar)
