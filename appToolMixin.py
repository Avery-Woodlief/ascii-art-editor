from appEditorCore import *

class ToolMixin(AppEditorCore):

    def register_tool(self, tool):
        self.tools[tool.name] = tool

    def select_tool(self, name):
        if self.current_tool is not None:
            self.current_tool.on_deselect(self)
        self.current_tool = self.tools[name]
        self.current_tool.on_select(self)

    # ===== TOOL EVENTS =====

    '''
    <Button-1> is LMB
    <Button-2> is scroll press
    <Button-3> is RMB
    <Button-4> is scroll press + scroll up
    <Button-5> is scroll press + scroll down
    #<Button-8> bottom thing on mouse
    #<Button-9> top thing on mouse
    '''


    #def func(self, e):
        #print("----")

    def bind_events(self):
        c = self.grid.canvas
        #c.bind("<Button-4>", lambda e: self.func(e))
        c.bind("<Button-1>", lambda e: self.current_tool.on_mouse_down(self, e))
        c.bind("<B1-Motion>", lambda e: self.current_tool.on_mouse_drag(self, e))
        c.bind("<ButtonRelease-1>", lambda e: self.current_tool.on_mouse_up(self, e))
        c.bind("<Motion>", lambda e: self.current_tool.on_mouse_move(self, e))
        c.bind("<Leave>", lambda e: self.current_tool.on_mouse_leave(self, e))

        self.root.bind("<plus>", lambda e: self.run_command("Increase Font Size"))
        self.root.bind("<minus>", lambda e: self.run_command("Decrease Font Size"))

        #c.bind("<Button-9>", lambda e: self.run_command("Increase Font Size"))
        #c.bind("<Button-8>", lambda e: self.run_command("Decrease Font Size"))
