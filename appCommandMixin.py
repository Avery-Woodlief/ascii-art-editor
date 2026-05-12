from appEditorCore import *
from ui_helper_funcs import *
from PIL import Image, ImageDraw, ImageFont

class CommandMixin(AppEditorCore):

    def register_command(self, command):
        self.commands[command.name] = command

    def run_command(self, name):
        self.commands[name].run(self)

    # ===== asset selection =====

    def select_asset(self, asset):
        self.selected_asset = asset
        self.root.title(f"ASCII Map Editor - Selected: {asset.rel_path}")

    # ===== FONT ADJUSTMENT COMMANDS =====

    def decrease_font_size(self):

        self.grid.set_font_size(self.selected_font_size.get() - 1)

    def increase_font_size(self):

        self.grid.set_font_size(self.selected_font_size.get() + 1)


    # ===== EXPORT to PNG COMMAND

    def export_ascii_to_png(self):
        print("Exporting txt map as PNG...")
        #print(f"the font is: {self.selected_font.get()}\nthe font size is: {self.selected_font_size.get()}")
        path = filedialog.asksaveasfilename(defaultextension=".png")
        #return
        lines = ["".join(row) for row in self.grid.data]
        #font = ImageFont.truetype(self.selected_font.get(), self.selected_font_size.get())
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",18)
        char_w = 11
        char_h = 20
        width = max(len(line) for line in lines) * char_w
        height = len(lines) * char_h
  
        img = Image.new("RGB", (width, height), "white")
        draw = ImageDraw.Draw(img)

        for row, line in enumerate(lines):
            draw.text((0, row * char_h), line, fill="black", font=font)

        img.save(path)

        return

    # ===== EXPORT to TXT COMMAND EXECUTABLE=====

    def export_map(self):
        path = filedialog.asksaveasfilename(defaultextension=".txt")
        if not path:
            return

        try:
            with open(path, "w", encoding="utf-8") as f:
                for row in self.grid.data:
                    f.write("".join(row) + "\n")
            messagebox.showinfo("Export Complete", f"Map exported to:\n{path}")
        except Exception as e:
            messagebox.showerror("Export Failed", str(e))

    # ===== GAUSSIAN FILL COMMAND EXECUTABLE=====

    def gaussian_fill(self):
        charset = self.gaussian.chars_use
        mu = self.gaussian.mu.get()
        sigma = self.gaussian.sigma.get()

        for r in range(self.grid.rows):
            for c in range(self.grid.cols):
                idx = round(random.gauss(mu, sigma))
                idx = max(0, min(len(charset) - 1, idx))
                self.grid.set(r, c, charset[idx])


