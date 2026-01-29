import tkinter as tk
root = tk.Tk()
root.title("Entry szöveg módosítása billentyű lenyomására")
root.geometry("800x600")
#szöveg beviteli mező
e = tk.Entry(root, width=40, font="Arial, 25")
e.grid(row=0, column=0)

def on_keypress_e(event):
    e.insert(tk.END, event.keysym)
    g.insert(0,f.get()+":")
root.bind("<KeyPress>", on_keypress_e)

f = tk.Entry(root, width=40, font="Ariel, 20")
f.grid(row=1, column=0)

root.mainloop()