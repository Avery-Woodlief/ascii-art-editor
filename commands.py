from baseClasses import *

# =========================
# COMMANDS
# =========================

class DecreaseFontSize(EditorCommand):
    name = "Decrease Font Size"

    def run(self, app):
        app.decrease_font_size()

class IncreaseFontSize(EditorCommand):
    name = "Increase Font Size"

    def run(self, app):
        app.increase_font_size()

class ExportPNGCommand(EditorCommand):
    name = "Export PNG"
   
    def run(self, app):
        app.export_ascii_to_png()

class ExportCommand(EditorCommand):
    name = "Export"

    def run(self, app):
        app.export_map()


class ClearCommand(EditorCommand):
    name = "Clear"

    def run(self, app):
        app.grid.clear()

class GaussianCharsCommand(EditorCommand):
    name = "Gaussian Chars"

    def run(self, app):
        app.process_gaussian_chars()

class GaussianCommand(EditorCommand):
    name = "Gaussian"

    def run(self, app):
        app.gaussian_fill()

class GaussianSettingsCommand(EditorCommand):
    name = "Gaussian Settings"

    def run(self, app):
        app.open_Gaussian_settings()


class BrushSettingsCommand(EditorCommand):
    name = "Brush Settings"

    def run(self, app):
        app.open_brush_settings()


class ReloadAssetsCommand(EditorCommand):
    name = "Reload Assets"

    def run(self, app):
        app.palette.load_assets()

