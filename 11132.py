import tkinter as tk 
from tkinter import messagebox
root = tk.Tk()
root.title("Gombnyomás esemény MESSAGEBOX segítségével.")
root.geometry("600x368")
root.resizable(False, False)
button = tk.Button(root, text="Kattints rám MESSAGEBOX-ban", command=lambda: messagebox.showinfo("Gombesemény", "A gombot megnyomtad"))
button.pack(padx=20, pady=20)
root.mainloop()
