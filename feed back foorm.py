import tkinter as tk 
root=tk.TK()

root.title("from inputs")


root.geometry("400x400")

heading=tk.Label(root,text="feed back form")

heading.grid(row=0,column=1,paddy=15)

filed1=tk.Label(root,text="Name")
filed1.grid(row=1,column=0,pady=10)
input1=tk.entry(root)
input1.grid(row=1,column=1,pady=10)


filed1=tk.Label(root,text="project type")
filed1.grid(row=2,column=0,pady=10)
input1=tk.entry(root)
input1.grid(row=2,column=1,pady=10)

filed1=tk.Label(root,text="college")
filed1.grid(row=3,column=0,pady=10)
input1=tk.entry(root)
input1.grid(row=3,column=1,pady=10)

filed1=tk.Label(root,text="roll number")
filed1.grid(row=4,column=0,pady=10)
input1=tk.entry(root)
input1.grid(row=4,column=1,pady=10)

filed1=tk.Label(root,text="mobile number")
filed1.grid(row=5,column=0,pady=10)
input1=tk.entry(root)
input1.grid(row=5,column=1,pady=10)


filed1=tk.Label(root,text="remarks")
filed1.grid(row=6,column=0,pady=10)
input1=tk.entry(root)
input1.grid(row=6,column=1,pady=10)


submit_btn.button(root,text="submit",bg=red,fg="blue")
submit_btn.grid(row=7,column=0,columnspan=3,paddy=20)

tk.mainloop()

