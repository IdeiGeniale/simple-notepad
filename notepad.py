import tkinter as tk
from tkinter import filedialog
from tkinter import simpledialog

window = tk.Tk()
window.title("player400l's Notepad!")
window.geometry("1280x1080")

menubar = tk.Menu(window)
window.config(menu=menubar)

file_menu = tk.Menu(menubar, tearoff=0)
menubar.add_cascade(label="File",
                    menu=file_menu)

edit_menu = tk.Menu(menubar, tearoff=0)
menubar.add_cascade(label="Edit", menu=edit_menu)

help_menu = tk.Menu(menubar, tearoff=0)
menubar.add_cascade(label="Help", menu=help_menu)

text_box = tk.Text(window, width=200, height=200, wrap="word", undo=True)
text_box.pack(fill="both", expand=True)

def exit_application():
    window.destroy()

file_menu.add_command(
    label="Exit",
    command=exit_application
)

def new_text_file():
    text_box.delete("1.0", tk.END)

file_menu.add_command(
    label="New...",
    command=new_text_file
)


def open_existing_text_file():
    file_path = filedialog.askopenfilename()

    if file_path:
      text_box.delete("1.0", tk.END)
      with open(file_path, "r") as file:
        content = file.read()
        text_box.insert("1.0", content)


file_menu.add_command(
    label="Open...",
    command=open_existing_text_file
)

def save_text_file():
    file_path = filedialog.asksaveasfilename()
    if file_path:
      content = text_box.get("1.0", tk.END)
      with open(file_path, "w") as file:
          file.write(content)

file_menu.add_command(
    label="Save...",
    command=save_text_file
)

def undo():
    try:
        text_box.edit_undo()
    except tk.TclError:
        pass

def redo():
    try:
        text_box.edit_redo()
    except tk.TclError:
        pass

edit_menu.add_command(
    label="Undo",
    command=undo
)

edit_menu.add_command(
    label="Redo",
    command=redo
)

def find_text():
    search_term = simpledialog.askstring("Find", "Find what:")

    text_box.tag_remove("found", "1.0", tk.END)

    if search_term:
        start = "1.0"

        while True:
            position = text_box.search(search_term, start, tk.END)

            if not position:
                break

            end = f"{position}+{len(search_term)}c"
            text_box.tag_add("found", position, end)
            start = end

        text_box.tag_config("found", background="yellow", foreground="black")

edit_menu.add_command(
    label="Find...",
    command=find_text
)

def replace_text():
    search_term = simpledialog.askstring("Replace", "Replace what:")

    if search_term:
        replace_with = simpledialog.askstring("Replace", "Replace with:")

        if replace_with is not None:
            content = text_box.get("1.0", tk.END)
            content = content.replace(search_term, replace_with)

            text_box.delete("1.0", tk.END)
            text_box.insert("1.0", content)

edit_menu.add_command(
    label="Replace...",
    command=replace_text
)
window.mainloop()
