
import tkinter as tk
root = tk.Tk()
tk.Label(root, text="Login").grid(row=0, column=0)
tk.Entry(root).grid(row=0, column=4)
tk.Button(root, text="Oke").grid(row=1, column=0, columnspan=2)
root.mainloop()