# Daily Notebook GUI App
import json
from datetime import datetime
import tkinter as tk
from tkinter import messagebox, simpledialog, scrolledtext

# -----------------------------
# Notebook Class
# -----------------------------
class Notebook:
    def __init__(self, filename="notebook.json"):
        self.filename = filename
        self.notes = self.load_notes()

    def load_notes(self):
        try:
            with open(self.filename, "r") as f:
                return json.load(f)
        except FileNotFoundError:
            return {}

    def save_notes(self):
        with open(self.filename, "w") as f:
            json.dump(self.notes, f, indent=4)

    def add_note(self, note):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.notes[timestamp] = note
        self.save_notes()

    def get_all_notes(self):
        return sorted(self.notes.items())

    def search_notes(self, keyword):
        return {time: note for time, note in self.notes.items() if keyword.lower() in note.lower()}

# -----------------------------
# GUI Functions
# -----------------------------
class NotebookApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Daily Notebook")
        self.notebook = Notebook()

        # Buttons
        tk.Button(root, text="Add Note", width=20, command=self.add_note).pack(pady=5)
        tk.Button(root, text="View Notes", width=20, command=self.view_notes).pack(pady=5)
        tk.Button(root, text="Search Notes", width=20, command=self.search_notes).pack(pady=5)
        tk.Button(root, text="Exit", width=20, command=root.quit).pack(pady=5)

    def add_note(self):
        note = simpledialog.askstring("Add Note", "Enter your note:")
        if note:
            self.notebook.add_note(note)
            messagebox.showinfo("Success", "Note added successfully!")

    def view_notes(self):
        notes = self.notebook.get_all_notes()
        if not notes:
            messagebox.showinfo("Notes", "No notes found.")
            return

        win = tk.Toplevel(self.root)
        win.title("All Notes")
        text_area = scrolledtext.ScrolledText(win, width=60, height=20)
        text_area.pack(padx=10, pady=10)
        for time, note in notes:
            text_area.insert(tk.END, f"{time}: {note}\n")
        text_area.config(state=tk.DISABLED)

    def search_notes(self):
        keyword = simpledialog.askstring("Search Notes", "Enter keyword to search:")
        if keyword:
            results = self.notebook.search_notes(keyword)
            if not results:
                messagebox.showinfo("Search Results", "No notes found with that keyword.")
                return

            win = tk.Toplevel(self.root)
            win.title("Search Results")
            text_area = scrolledtext.ScrolledText(win, width=60, height=20)
            text_area.pack(padx=10, pady=10)
            for time, note in results.items():
                text_area.insert(tk.END, f"{time}: {note}\n")
            text_area.config(state=tk.DISABLED)

# -----------------------------
# Run the App
# -----------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = NotebookApp(root)
    root.mainloop()

