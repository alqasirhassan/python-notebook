# Daily Notebook App
import json
from datetime import datetime

# -----------------------------
# Notebook Class
# -----------------------------
class Notebook:
    def __init__(self, filename="notebook.json"):
        self.filename = filename
        self.notes = self.load_notes()

    def load_notes(self):
        """Load notes from file"""
        try:
            with open(self.filename, "r") as f:
                return json.load(f)
        except FileNotFoundError:
            return {}

    def save_notes(self):
        """Save notes to file"""
        with open(self.filename, "w") as f:
            json.dump(self.notes, f, indent=4)

    def add_note(self, note):
        """Add a note with timestamp"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.notes[timestamp] = note
        self.save_notes()
        print("Note added successfully!")

    def view_notes(self):
        """View all notes"""
        if not self.notes:
            print("No notes found.")
        else:
            print("\n--- Your Notes ---")
            for time, note in sorted(self.notes.items()):
                print(f"{time}: {note}")

    def search_notes(self, keyword):
        """Search notes by keyword"""
        results = {time: note for time, note in self.notes.items() if keyword.lower() in note.lower()}
        if not results:
            print("No notes found with that keyword.")
        else:
            print("\n--- Search Results ---")
            for time, note in results.items():
                print(f"{time}: {note}")

# -----------------------------
# Main Program
# -----------------------------
def main():
    notebook = Notebook()

    while True:
        print("\nDaily Notebook Menu:")
        print("1. Add Note")
        print("2. View Notes")
        print("3. Search Notes")
        print("4. Exit")

        choice = input("Choose an option (1-4): ")

        if choice == "1":
            note = input("Enter your note: ")
            notebook.add_note(note)
        elif choice == "2":
            notebook.view_notes()
        elif choice == "3":
            keyword = input("Enter keyword to search: ")
            notebook.search_notes(keyword)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

# -----------------------------
# Run the App
# -----------------------------
if __name__ == "__main__":
    main()

