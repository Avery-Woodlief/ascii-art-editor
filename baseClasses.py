# =========================
# BASE SYSTEM
# =========================

class EditorTool:
    name = "Tool"

    def on_select(self, app):
        pass

    def on_deselect(self, app):
        pass

    def on_mouse_down(self, app, e):
        pass

    def on_mouse_drag(self, app, e):
        pass

    def on_mouse_up(self, app, e):
        pass

    def on_mouse_move(self, app, e):
        pass

    def on_mouse_leave(self, app, e):
        pass


class EditorCommand:
    name = "Command"

    def run(self, app):
        pass


class EditorPlugin:
    def register(self, app):
        pass


