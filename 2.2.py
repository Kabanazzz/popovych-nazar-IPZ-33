
import tkinter as tk
def click():
    print("Click:3")
    root = tk.Tk()
    b = tk.Button(root, text="Click", command=click)
    b.pack()
    root.mainloop()