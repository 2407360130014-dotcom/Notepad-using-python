# Text editor App  .........Notes App

# tkinter : module(single file) and library(collection of module)
# import tkinter for creating GUI(graphical user interface) apps

import tkinter as tk

from tkinter import filedialog, messagebox

# main window code
root = tk.Tk()
root.title("Simple Text Editor")
root.geometry("800x600")

# create text area
text = tk.Text(
    root,
    wrap = tk.WORD, # wrap the text by world
    font = ("Helvetica",12)
)

text.pack(expand=True,fill=tk.BOTH)

# main logic start now
# Function 1

def new_file():
    text.delete(1.0,tk.END)

# Function 2- to open a new channel
def open_file():
    # open file dialogue
    file_path = filedialog.askopenfilename(
        defaultextension=".txt",
        filetypes=[("Text Files","*.txt")]

    )
    if file_path:
        # open selected  file
        with open(file_path,"r") as file:
            text.delete(1.0,tk.END)
            text.insert(tk.END,file.read())

# Function 3 - save the file
def save_file():
    #open save file dialogue
    file_path = filedialog.asksaveasfilename(
        defaultextension= ".txt",
        filetypes=[("Text Files","*.txt")]
    )

    if file_path:
        with open(file_path,"w") as file:
            file.write(text.get(1.0,tk.END))

    messagebox.showinfo("Info","File saved Successfully.")

    #Menu Bar

menu = tk.Menu(root)   
root.config(menu=menu) 

file_menu = tk.Menu(root)

# New, open FIle, Save,Exit

#add file menu to menu bar

menu.add_cascade(label="File",menu=file_menu)
# menu.add_cascade(label="Help",menu=file_menu)

file_menu.add_command(label="New",command=new_file)
file_menu.add_command(label="Open",command=open_file)
file_menu.add_command(label="Save",command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Exit",command=root.quit)


     
    





# it starts and keep the window open
root.mainloop()


