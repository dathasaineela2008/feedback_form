import tkinter as tk

root = tk.Tk()
tk.Label(root, text="Name").pack()
tk.Entry(root).pack()
# Repeat for Email, Rating, Comments
tk.Button(root, text="Submit").pack()
root.mainloop()
