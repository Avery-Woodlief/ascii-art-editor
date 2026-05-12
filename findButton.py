import tkinter as tk

def mouse_pressed(event):
    print("button number:", event.num)

root = tk.Tk()
root.geometry("400x300")

root.bind("<Button>", mouse_pressed)   # catches any mouse button press

root.mainloop()
