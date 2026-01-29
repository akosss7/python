import tkinter as tk

from tkinter import *
root = tk.Tk()
root.state("zoomed")
#kave = Label(root,text="Kávé",bg="brown", fg="white",font="Arial").grid(row=1, column=1)
#mez = Label(root,text="Méz",bg="gold",font="Arial").grid(row=2,column=2)
#kanal = Label(root,text="Kanál",bg="lightgray",font="Arial").grid(row=1,column=3)
#kave = Label(root,text="Kávé").pack(side="left")
#mez = Label(root,text="Méz").pack(side="bottom")
#kanal = Label(root,text="Kanál").pack(side="right"
kave = Label(root,text="Kávé",bg="brown", fg="white",font="Arial").place(x=1, y=1)
mez = Label(root,text="Méz",bg="gold",font="Arial").place(x=950, y=500)
kanal = Label(root,text="Kanál",bg="lightgray",font="Arial").place(x=1870, y=1)
root.title("Guten Tag")
root.geometry("500x300+100+100")

root.mainloop()
 