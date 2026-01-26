
import tkinter as tk
def calc():
    result.set(int(a.get()) + int (b.get()))
    
root = tk.Tk()
a = tk.Entry(root)
b = tk.Entry(root)
result = tk.StringVar()

a.pack(); b.pack()
tk.Button(root, text="Sum", command=calc).pack()
tk.Label(root, textvariable=result).pack()
root.mainloop()
