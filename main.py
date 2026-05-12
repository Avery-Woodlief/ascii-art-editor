#import os
import math
import random
import tkinter as tk
from tkinter import filedialog, messagebox, font
import tkinter.font as tkfont
from baseClasses import *
from assetDiscovery import *
from tools import *
from commands import *
#from ui_helper_funcs import *
from appInteractionStateMixin import *
from appToolMixin import *
from appCommandMixin import *
from appWindowMixin import *




# =========================
# PLUGINS
# =========================

class CorePlugin(EditorPlugin):
    def register(self, app):
        app.register_tool(BrushTool())
        app.register_tool(StampTool())
        app.register_tool(ScrambleTool())
        app.register_tool(GrabTool())
        app.register_tool(LassoTool())
        app.select_tool("Scramble")

        app.register_command(ExportCommand())
        app.register_command(ClearCommand())
        app.register_command(GaussianCharsCommand())
        app.register_command(GaussianCommand())
        app.register_command(GaussianSettingsCommand())
        app.register_command(BrushSettingsCommand())
        app.register_command(ReloadAssetsCommand())
        app.register_command(ExportPNGCommand())

        app.register_command(IncreaseFontSize())
        app.register_command(DecreaseFontSize())
        
        


# =========================
# APP
# =========================

class App(ToolMixin, CommandMixin, WindowMixin, InteractionStateMixin):
    def __init__(self, root):

        super().__init__(root)
        self.plugins = []

        self.register_plugin(CorePlugin())

        self.build_left_panel()
        self.build_toolbar_menu()
        self.bind_events()

    def register_plugin(self, plugin):
        self.plugins.append(plugin)
        plugin.register(self)
    


# =========================
# RUN
# =========================

if __name__ == "__main__":
    root = tk.Tk(className="ASCII ASSET EDITOR")
    app = App(root)
    root.mainloop()
