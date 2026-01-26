
from tkinter import *
from tkinter import messagebox
root = Tk()
menu = Menu(root)
root.config(menu=menu)

file_menu = Menu(menu)
menu.add_cascade(label="Click here", menu=file_menu)
file_menu.add_command(label="What is this?", command=lambda: messagebox.showinfo("LoL", "Why you here?"))
root.mainloop()