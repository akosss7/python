from tkinter import *
root = Tk()
n = Label(root, text='Kávé')
k = Label(root, text='Méz')
l = Label(root, text='Kanál')

n.grid(row=0, column=0)
k.grid(row=1, column=1)
l.grid(row=0, column=2)

root.mainloop()