import tkinter as tk
from tkinter import messagebox
import os


class Post:
    def __init__(self, username, title, content):
        self.username = username
        self.title = title
        self.content = content

    def save_to_file(self):
        filename = f"{self.username}_{self.title}.txt"
        try:
            with open(filename, "w") as file:
                file.write(f"Author: {self.username}\n")
                file.write(f"Title: {self.title}\n\n")
                file.write(self.content)
            messagebox.showinfo("Success", "Post saved successfully!")
        except Exception as e:
            messagebox.showerror("Error", str(e))



def save_post():
    username = entry_name.get()
    title = entry_title.get()
    content = text_content.get("1.0", tk.END)

    # Error handling
    if username == "" or title == "" or content.strip() == "":
        messagebox.showwarning("Warning", "All fields are required!")
        return

    post = Post(username, title, content)
    post.save_to_file()
    load_posts()


def load_posts():
    listbox.delete(0, tk.END)
    files = [f for f in os.listdir() if f.endswith(".txt")]

    for file in files:
        listbox.insert(tk.END, file)


def view_post():
    try:
        selected = listbox.get(listbox.curselection())
        with open(selected, "r") as file:
            content = file.read()

        text_display.delete("1.0", tk.END)
        text_display.insert(tk.END, content)

    except:
        messagebox.showerror("Error", "Please select a post")




root = tk.Tk()
root.title("MiniBlog App")
root.geometry("600x500")

# Labels
tk.Label(root, text="Name").pack()
entry_name = tk.Entry(root)
entry_name.pack()

tk.Label(root, text="Title").pack()
entry_title = tk.Entry(root)
entry_title.pack()

tk.Label(root, text="Content").pack()
text_content = tk.Text(root, height=5)
text_content.pack()

# Button
tk.Button(root, text="Save Post", command=save_post).pack()

# Listbox for files
tk.Label(root, text="Saved Posts").pack()
listbox = tk.Listbox(root)
listbox.pack()


tk.Button(root, text="View Post", command=view_post).pack()


text_display = tk.Text(root, height=10)
text_display.pack()


load_posts()

root.mainloop()