import tkinter as tk 
def on_key_press(event):
    """Billentyű lenyomás esemény kiírás TERMINÁLRA"""
    print("")
root = tk.Tk()
root.title("Billentyű lenyomás esemény kiírás TERMINÁLRA")
root.geometry("600x400")
root.bind("<KeyPress>", on_key_press())
root.mainloop()
