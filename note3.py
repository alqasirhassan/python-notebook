import json
from datetime import datetime
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext

# -----------------------------
# Notebook Logic
# -----------------------------
class Notebook:
    def __init__(self, filename="notebook.json"):
        self.filename = filename
        self.notes = self.load_notes()

    def load_notes(self):
        try:
            with open(self.filename, "r") as f:
                data = json.load(f)
                if isinstance(data, list):
                    return data
                return []
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def save_notes(self):
        with open(self.filename, "w") as f:
            json.dump(self.notes, f, indent=4)

    def add_note(self, text, category, priority):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.notes.append({
            "timestamp": timestamp,
            "note": text,
            "category": category,
            "priority": priority
        })
        self.save_notes()

    def get_notes(self, category=None, priority=None):
        results = self.notes
        if category:
            results = [n for n in results if n["category"] == category]
        if priority:
            results = [n for n in results if n["priority"] == priority]
        return results

    def search_notes(self, keyword):
        return [n for n in self.notes if keyword.lower() in n["note"].lower()]

# -----------------------------
# GUI App
# -----------------------------
class NotebookApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Daily Notebook")
        self.root.geometry("900x750")
        self.root.resizable(False, False)
        self.notebook = Notebook()

        self.style = ttk.Style()
        self.style.theme_use("clam")
        self.style.configure("Treeview", rowheight=25)
        self.style.configure("TButton", font=("Helvetica", 11))
        self.style.configure("TLabel", font=("Helvetica", 11))

        self.create_widgets()
        self.update_notes_tree()

    def create_widgets(self):
        # --- Top frame for Add/Search/Filter ---
        frame_top = ttk.Frame(self.root)
        frame_top.pack(pady=10, fill="x")

        # Add Note Section
        ttk.Label(frame_top, text="New Note:").grid(row=0, column=0, padx=5, pady=5)
        self.note_entry = ttk.Entry(frame_top, width=40)
        self.note_entry.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(frame_top, text="Category:").grid(row=0, column=2, padx=5, pady=5)
        self.category_var = tk.StringVar()
        self.category_dropdown = ttk.Combobox(frame_top, textvariable=self.category_var)
        self.category_dropdown["values"] = ("Work", "Personal", "Study", "Other")
        self.category_dropdown.current(3)
        self.category_dropdown.grid(row=0, column=3, padx=5, pady=5)

        ttk.Label(frame_top, text="Priority:").grid(row=0, column=4, padx=5, pady=5)
        self.priority_var = tk.StringVar()
        self.priority_dropdown = ttk.Combobox(frame_top, textvariable=self.priority_var)
        self.priority_dropdown["values"] = ("High", "Medium", "Low")
        self.priority_dropdown.current(1)
        self.priority_dropdown.grid(row=0, column=5, padx=5, pady=5)

        ttk.Button(frame_top, text="Add Note", command=self.add_note).grid(row=2, column=0, padx=10)

        # Search Section
        ttk.Label(frame_top, text="Search:").grid(row=3, column=0, padx=5, pady=5)
        self.search_entry = ttk.Entry(frame_top, width=40)
        self.search_entry.grid(row=3, column=1, padx=5, pady=5)
        ttk.Button(frame_top, text="Search", command=self.search_notes).grid(row=3, column=2, padx=5)

        # Filter Section
        ttk.Label(frame_top, text="Filter Category:").grid(row=2, column=2, padx=5)
        self.filter_category = tk.StringVar()
        self.filter_category_dropdown = ttk.Combobox(frame_top, textvariable=self.filter_category)
        self.filter_category_dropdown["values"] = ("All", "Work", "Personal", "Study", "Other")
        self.filter_category_dropdown.current(0)
        self.filter_category_dropdown.grid(row=2, column=3, padx=5)

        ttk.Label(frame_top, text="Filter Priority:").grid(row=2, column=4, padx=5)
        self.filter_priority = tk.StringVar()
        self.filter_priority_dropdown = ttk.Combobox(frame_top, textvariable=self.filter_priority)
        self.filter_priority_dropdown["values"] = ("All", "High", "Medium", "Low")
        self.filter_priority_dropdown.current(0)
        self.filter_priority_dropdown.grid(row=2, column=5, padx=5)

        ttk.Button(frame_top, text="Apply Filter", command=self.apply_filter).grid(row=3, column=4, padx=5)

        # --- Middle frame for Treeview ---
        columns = ("Timestamp", "Note", "Category", "Priority")
        self.tree = ttk.Treeview(self.root, columns=columns, show="headings", height=20)
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=180 if col != "Note" else 300)
        self.tree.pack(padx=10, pady=10)
        self.tree.bind("<Double-1>", self.show_note_popup)

    # -----------------------------
    # Functions
    # -----------------------------
    def add_note(self):
        text = self.note_entry.get()
        category = self.category_var.get()
        priority = self.priority_var.get()
        if not text.strip():
            messagebox.showwarning("Input Error", "Note text cannot be empty!")
            return
        self.notebook.add_note(text, category, priority)
        self.note_entry.delete(0, tk.END)
        self.update_notes_tree()

    def update_notes_tree(self, notes=None):
        for row in self.tree.get_children():
            self.tree.delete(row)
        if notes is None:
            notes = self.notebook.notes
        for note in notes:
            self.tree.insert("", tk.END, values=(note["timestamp"], note["note"], note["category"], note["priority"]),
                             tags=(note["priority"],))
        self.tree.tag_configure("High", background="#f28b82")   # Red
        self.tree.tag_configure("Medium", background="#fff475") # Yellow
        self.tree.tag_configure("Low", background="#ccff90")    # Green

    def search_notes(self):
        keyword = self.search_entry.get()
        if keyword.strip() == "":
            self.update_notes_tree()
        else:
            results = self.notebook.search_notes(keyword)
            self.update_notes_tree(results)

    def apply_filter(self):
        category = self.filter_category.get()
        priority = self.filter_priority.get()
        if category == "All":
            category = None
        if priority == "All":
            priority = None
        results = self.notebook.get_notes(category=category, priority=priority)
        self.update_notes_tree(results)

    def show_note_popup(self, event):
        selected_item = self.tree.selection()[0]
        note_values = self.tree.item(selected_item, "values")
        timestamp, note, category, priority = note_values
        popup = tk.Toplevel(self.root)
        popup.title("Note Details")
        popup.geometry("400x250")
        ttk.Label(popup, text=f"Timestamp: {timestamp}").pack(pady=5)
        ttk.Label(popup, text=f"Category: {category}").pack(pady=5)
        ttk.Label(popup, text=f"Priority: {priority}").pack(pady=5)
        ttk.Label(popup, text="Note:").pack(pady=5)
        txt = scrolledtext.ScrolledText(popup, width=40, height=8)
        txt.pack(pady=5)
        txt.insert(tk.END, note)
        txt.configure(state="disabled")

# -----------------------------
# Run App
# -----------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = NotebookApp(root)
    root.mainloop()

