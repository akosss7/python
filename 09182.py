from tkinter import *
 
root = Tk(screenName=None, baseName=None, className='Tk')
root.title("A Boronkay")
root.geometry("800x600")

Label(root, text="A Boronkay", font=("Arial", 28), fg="white", background="magenta").place(padx=50, pady=50)
Label(root, text="75", font=("Consolas", 72), fg="blue", background="yellow").place(padx=150, pady=150)
Label(root, text="éves", font=("Arial", 28), fg="red", background="lightblue").place(padx=250, pady=250)
 
root.mainloop()