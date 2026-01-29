import tkinter as tk
from tkinter import messagebox 

# Eseménykezelő: listaelem kiválasztása
def kapcsolat_kivalasztva(event):
    valasztas = listbox.curselection()
    if valasztas:
        tipus = listbox.get(valasztas[0])
        messagebox.showinfo("Kapcsolat kiválasztva", f"A kiválasztott kapcsolat: {tipus}")

# Fő ablak létrehozása
ablak = tk.Tk()
ablak.title("Kapcsolat típus választó")
ablak.geometry("300x200")

# Listbox létrehozása a bal oldalon
listbox = tk.Listbox(ablak, height=6, font=("Arial", 12))
listbox.pack(side="left", fill="both", expand=True, padx=10, pady=10)

# Listához kapcsolattípusok hozzáadása
kapcsolat_tipusok = ["DHCP", "Static IP", "PPPoe", "PPTP", "L2TP", "Telstra Cable"]
for tipus in kapcsolat_tipusok:
    listbox.insert(tk.END, tipus)

# Esemény bekötése: dupla kattintás vagy Enter gomb
listbox.bind("<Double-Button-1>", kapcsolat_kivalasztva)
listbox.bind("<Return>", kapcsolat_kivalasztva)

# Ablak futtatása
ablak.mainloop()
 