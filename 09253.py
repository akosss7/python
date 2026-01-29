from tkinter import *
from tkinter import messagebox

def hahu():
    print("Szia!")
    print("Viszlát!")
   
hahu()

def hahu2():
    xyz = messagebox.showinfo("12 I-P","GOAT")
    root = Tk()
    Bori =Button(TOP,text="Gomb",command=hahu2())
    Bori.place(x=42,y=67)
    root.mainloop()

