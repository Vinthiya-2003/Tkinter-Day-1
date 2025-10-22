# todo_list.py
import tkinter as tk
from tkinter import messagebox

APP_TITLE = "Simple To-Do List"

class TodoApp:
    def __init__(self, root):
        self.root = root
        root.title(APP_TITLE)
        root.geometry("400x400")
        root.resizable(False, False)

        # --- Entry for new task ---
        self.task_var = tk.StringVar()
        tk.Label(root, text="Enter a Task:", font=("Arial", 11)).pack(pady=(10, 5))
        self.entry = tk.Entry(root, textvariable=self.task_var, width=35, font=("Arial", 12))
        self.entry.pack(pady=(0, 10))
        self.entry.focus_set()

        # --- Buttons ---
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=5)

        add_btn = tk.Button(btn_frame, text="Add Task", width=12, command=self.add_task)
        add_btn.pack(side="left", padx=5)

        del_btn = tk.Button(btn_frame, text="Delete Task", width=12, command=self.delete_task)
        del_btn.pack(side="left", padx=5)

        clear_btn = tk.Button(btn_frame, text="Clear All", width=12, command=self.clear_all)
        clear_btn.pack(side="left", padx=5)

        # --- Listbox for showing tasks ---
        tk.Label(root, text="Your Tasks:", font=("Arial", 11, "bold")).pack(pady=(15, 5))
        self.listbox = tk.Listbox(root, width=45, height=12, font=("Arial", 11))
        self.listbox.pack(padx=10, pady=(0, 10))

    def add_task(self):
        """Add a task to the list."""
        task = self.task_var.get().strip()
        if not task:
            messagebox.showinfo("Info", "Please enter a task before adding.")
            return
        self.listbox.insert(tk.END, f"• {task}")
        self.task_var.set("")

    def delete_task(self):
        """Delete the selected task."""
        try:
            selected = self.listbox.curselection()
            if not selected:
                messagebox.showinfo("Info", "Select a task to delete.")
                return
            self.listbox.delete(selected)
        except Exception as e:
            messagebox.showerror("Error", f"Unable to delete task: {e}")

    def clear_all(self):
        """Clear all tasks."""
        if messagebox.askyesno("Confirm", "Are you sure you want to clear all tasks?"):
            self.listbox.delete(0, tk.END)

# --- Run App ---
if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()
