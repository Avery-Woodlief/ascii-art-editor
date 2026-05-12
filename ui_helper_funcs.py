import tkinter as tk

# color hex code
 # "#RR GG BB" typed in as "#RRGGBB"
 # RECALL: hex is base 16

def create_tkWindow(topLevel, title_, dimensions, resizableX, resizableY, transient_, protocol_, recall):
    tkWindow = tk.Toplevel(topLevel)
    tkWindow.title(title_)
    tkWindow.geometry(dimensions)
    tkWindow.resizable(resizableX, resizableY)
    tkWindow.transient(transient_)
    tkWindow.protocol(protocol_, recall)
    return tkWindow

def create_tkScale(master, min_=0, max_=1, resolution_=1, orientation="horizontal", recall=None, default_value=0,padx_=0, pady_=0):
    slider = tk.Scale(master, from_=min_, to=max_, resolution=resolution_, orient=orientation, command=recall)
    slider.set(default_value)
    slider.pack(fill="x", padx=padx_, pady=pady_)
    return slider

def create_tkLabel(master, text_="", font_=None, anchor_="w", justify_="left", bg_="grey", fg_="#000", wraplength_=None, padx_=None, pady_=None):
    label = tk.Label(master, text=text_, font=font_, anchor=anchor_, justify=justify_,bg=bg_, fg=fg_, wraplength=wraplength_)
    label.pack(fill="x", padx=padx_, pady=pady_)
    return label

def create_tkButton(app, master, text_, command_, pady_):
    button = tk.Button(master, text=text_, command=lambda: app.run_command(command_))
    button.pack(fill="x", pady=pady_)

def create_tkCheckbutton(container, text_, variable_, recall, pady_):
    check = tk.Checkbutton(
        container,
        text=text_,
        variable=variable_,
        command=recall
    )
    check.pack(anchor="w", pady=pady_)
    
def create_tkOptionMenu(container, variable, menu_label, options, recall):
    var = tk.StringVar(value=variable)
    tk.Label(container, text=menu_label).pack(anchor="w")
    options_menu = tk.OptionMenu(container,var,options[0],command=recall)
    options_menu.pack(fill="x", pady=(0, 10))

    for i in range(1, len(options)):
        options_menu['menu'].add_command(label=options[i], command=tk._setit(var, options[i], recall))
