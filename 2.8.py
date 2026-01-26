import tkinter as tk
root = tk.Tk()
canvas = tk.Canvas(root, width=800, height=1000)
canvas.pack()
canvas.create_rectangle(560, 550, 150, 150, fill="green")
canvas = tk.Canvas(root, width=800, height=1000)
canvas.pack()
canvas.create_rectangle(550, 550, 150, 150, fill="pink")
root.mainloop()