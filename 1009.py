import tkinter as tk
from tkinter import messagebox, filedialog
import ipaddress

# === Főablak létrehozása ===
root = tk.Tk()
root.title("Linksys WRT54G-EU")
root.resizable(False, False)
root.geometry("800x600")

# Window1 ablak megnyitása
def open_window1():
    open_window1 = tk.Toplevel(root)
    open_window1.title("Internet connection type: PPPoE")
    open_window1.geometry("500x250")
    open_window1.resizable(False, False) 
    open_window1.grab_set()  # Modalitás beállítása
    open_window1.focus_set() # Fókusz az új ablakra helyezése
    open_window1.transient(root)  # Főablak fölé helyezés  

    

    # Keret létrehozása a kép számára
    frame = tk.Frame(open_window1, width=500, height=250)   
    #frame.grid(row=0, column=0, columnspan=5, rowspan=5)
    frame.grid_propagate(False)  # Méret rögzítése
    frame.update()  # Frissítés a méret helyes beállításához
    frame.pack_propagate(False)  # Ne engedje a keret méretének változtatását a benne lévő widgetek miatt
    frame.place(x=10, y=10)  # Keret elhelyezése a kívánt pozícióban  

    # Kép betöltése
    photo = tk.PhotoImage(file='C:/temp/WRT54GL_Basic_Setup_Static_IP_.png')

    # Cimke a képnek
    image_label = tk.Label(frame, image=photo)
    image_label.place(x=0, y=0)

    close_button = tk.Button(frame, text="Bezárás", command=open_window1.destroy)
    close_button.grid(row=6, column=3, columnspan=2, pady=10)

# Window2 ablak megnyitása
def open_window2():
    open_window2 = tk.Toplevel(root)
    open_window2.title("Internet connection type: PPPoE")
    open_window2.geometry("310x250")
    open_window2.resizable(False, False) 
    open_window2.grab_set()  # Modalitás beállítása
    open_window2.focus_set() # Fókusz az új ablakra helyezése
    open_window2.transient(root)  # Főablak fölé helyezés  

    close_button = tk.Button(open_window2, text="Bezárás", command=open_window2.destroy)
    close_button.grid(row=6, column=3, columnspan=2, pady=10)

# === Menü létrehozása ===
menubar = tk.Menu(root)

# File menü
filemenu = tk.Menu(menubar, tearoff=0)
menubar.add_cascade(label="File", menu=filemenu)
filemenu.add_command(label="New", command=lambda: print("New selected"), state="disabled")
filemenu.add_command(label="Open", command=lambda: filedialog.askopenfilename(), state="normal")
filemenu.add_separator()
filemenu.add_command(label="Exit", command=root.quit)

#Recentmenu
recentMenu = tk.Menu(menubar, tearoff=0)
recentMenu.add_command(label="Static IP", command=open_window1, state="normal")
recentMenu.add_command(label="PPPoE", command=open_window2, state="normal")
recentMenu.add_command(label="PPZP", command=open_window2, state="normal")
recentMenu.add_command(label="L2TP", command=open_window2, state="normal")
recentMenu.add_command(label="Telstra Cable", command=open_window2, state="normal")

#BasicSetup menü
basicsetupmenu = tk.Menu(menubar, tearoff=0) 
menubar.add_cascade(label="Setup", menu=basicsetupmenu)
basicsetupmenu.add_cascade(label="Basic Setup", menu=recentMenu) 
basicsetupmenu.add_separator()
basicsetupmenu.add_command(label="Tanóra", command=lambda: print("Tanulók"), state="normal")

helpmenu = tk.Menu(menubar, tearoff=0)
menubar.add_cascade(label="Help", menu=helpmenu)
helpmenu.add_command(label="About", command=lambda: messagebox.showinfo("About", "Linksys WRT54G-EU Setup Tool\nVerzió 1.0"))

settingsmenu = tk.Menu(menubar, tearoff=0)
menubar.add_cascade(label="Settings", menu=settingsmenu)
settingsmenu.add_command(label="Preferences")
settingsmenu.add_command(label="Style Configurator")
settingsmenu.add_command(label="Shortcut Mapper")
settingsmenu.add_command(label="Import")
settingsmenu.add_command(label="Edit Popup ContextMenu")

runmenu = tk.Menu(menubar, tearoff=0)
menubar.add_cascade(label="Run", menu=runmenu)
runmenu.add_command(label="Run...")
runmenu.add_command(label="Get PHP help")
runmenu.add_command(label="Wikipedia Search")
runmenu.add_command(label="Open selected file path in new instance")
runmenu.add_command(label="Modify Shortcut/Delete Command...")

# Menü hozzárendelése az ablakhoz
root.config(menu=menubar)

if __name__ == "__main__":
    root.mainloop()