import tkinter as tk
from tkinter import *

root = tk.Tk()
root.title('Frame')

frame = LabelFrame(root, text="This is my Frame...", padx=5, pady=5)
frame.pack(padx=10, pady=10)

root.mainloop()
