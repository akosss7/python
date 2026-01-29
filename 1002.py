import tkinter as tk


# Ablak létrehozása

root = tk.Tk()

root.title("WRT54GL-EU")

root.geometry("250x200")


# Címke létrehozása

label = tk.Label(root, text="label")

label.place


# Listaelemek

elemek = ["DHCP", "Static IP", "PPPoE", "PPTP", "L2TP", "Telstra Cable"]


# Listbox létrehozása és feltöltése

listbox = tk.Listbox(root)

for item in elemek:

listbox.insert(tk.END, item)

listbox.place(x=)


# Eseménykezelő függvény a listaválasztáshoz

def on_listbox_select(event):

selection = listbox.curselection()

if selection:

index = selection[0]

selected_text = listbox.get(index)

label.config(text=selected_text)


# Listbox esemény összekapcsolása a függvénnyel

listbox.bind("<<ListboxSelect>>", on_listbox_select)


# Fő eseményciklus indítása

root.mainloop()