
from tkinter import filedialog, Tk
root = Tk()
root.withdraw()
filename = filedialog.askopenfilename()
print(filename)