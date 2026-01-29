import tkinter as tk 
def on_click():
    """Eseménykezelő függvény"""
    print("A gombot megnyomtad!")
root = tk.Tk()
root.title("Gombnyomás esemény fügvénnyel")
root.geometry("452x368")
root.resizable(False, False)
button = tk.Button(root, text="Kattints rám", command=on_click)
button.pack(padx=20, pady=20)
root.mainloop()