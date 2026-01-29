import tkinter as tk
from tkinter import messagebox
import webbrowser

def show_message():
    messagebox.showinfo("Üzenet", "Ez egy felugró ablak")

def open_browser():
    webbrowser.open("https://www.google.com/")
root = tk.Tk()
root.title("Berecz Ákos")
root.geometry("800x600")

label = tk.Label(root, text="Nem csatlakoztatok USB-t", font=("Arial",16))
label.pack(pady=20)

button1 = tk.Button(root, text="Üzenet", command=show_message)
button1.pack(pady=10)

button2 = tk.Button(root, text="Böngésző megnyitása", command=open_browser)
button2.pack(pady=10)

root.mainloop()
