from tkinter import *
from tkinter import messagebox

def hahu():
    print("Szia!")
    print("Viszlát!")

hahu()

def hahu2():
    messagebox.showinfo("12 I-P", "GOAT")

root = Tk()
root.title("Példa Ablak")
root.geometry("200x150")


Bori = Button(root, text="Bori", command=hahu2)
Bori.place(x=50, y=50)
Laci = Button(root, text="Laci", command=hahu2)
Laci.place(x=100, y=100)
Adri = Button(root, text="Adri", command=hahu2)
Adri.place(x=150, y=150)

root.mainloop()
