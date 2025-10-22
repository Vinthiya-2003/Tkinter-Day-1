# contact_form.py
import tkinter as tk
from tkinter import messagebox
import json
import os
from datetime import datetime

APP_TITLE = "Simple Contact Form"

class ContactForm:
    def __init__(self, root):
        self.root = root
        root.title(APP_TITLE)
        root.geometry("450x400")
        root.resizable(False, False)
        pad = 8

        # --- Labels and Input widgets (using grid layout) ---
        # Name
        tk.Label(root, text="Name:", anchor="w").grid(row=0, column=0, sticky="w", padx=pad, pady=(15,6))
        self.name_var = tk.StringVar()
        self.name_entry = tk.Entry(root, textvariable=self.name_var, width=40)
        self.name_entry.grid(row=0, column=1, columnspan=2, padx=pad, pady=(15,6))

        # Email
        tk.Label(root, text="Email:", anchor="w").grid(row=1, column=0, sticky="w", padx=pad, pady=6)
        self.email_var = tk.StringVar()
        self.email_entry = tk.Entry(root, textvariable=self.email_var, width=40)
        self.email_entry.grid(row=1, column=1, columnspan=2, padx=pad, pady=6)

        # Message (Text widget)
        tk.Label(root, text="Message:", anchor="nw").grid(row=2, column=0, sticky="nw", padx=pad, pady=6)
        self.message_text = tk.Text(root, width=40, height=10, wrap="word")
        self.message_text.grid(row=2, column=1, columnspan=2, padx=pad, pady=6)

        # Submit button
        submit_btn = tk.Button(root, text="Submit", width=12, command=self.on_submit)
        submit_btn.grid(row=3, column=1, sticky="e", padx=pad, pady=(10,15))

        clear_btn = tk.Button(root, text="Clear", width=12, command=self.clear_form)
        clear_btn.grid(row=3, column=2, sticky="w", padx=pad, pady=(10,15))

        # Folder to save submissions
        self.save_dir = os.path.join(os.path.expanduser("~"), "contact_submissions")
        os.makedirs(self.save_dir, exist_ok=True)

        # Focus cursor on Name input
        self.name_entry.focus_set()

    def on_submit(self):
        name = self.name_var.get().strip()
        email = self.email_var.get().strip()
        message = self.message_text.get("1.0", tk.END).strip()

        # --- Basic validation ---
        if not name:
            messagebox.showwarning("Validation", "Please enter your name.")
            self.name_entry.focus_set()
            return
        if not email:
            messagebox.showwarning("Validation", "Please enter your email.")
            self.email_entry.focus_set()
            return
        if "@" not in email or "." not in email.split("@")[-1]:
            messagebox.showwarning("Validation", "Please enter a valid email address.")
            self.email_entry.focus_set()
            return
        if not message:
            messagebox.showwarning("Validation", "Please type a message.")
            self.message_text.focus_set()
            return

        # --- Prepare submission data ---
        submission = {
            "name": name,
            "email": email,
            "message": message,
            "submitted_at": datetime.now().isoformat()
        }

        # Save to a JSON file
        filename = f"submission_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        path = os.path.join(self.save_dir, filename)
        try:
            with open(path, "w", encoding="utf-8") as f:
                json.dump(submission, f, ensure_ascii=False, indent=2)
            messagebox.showinfo("Success", f"Thank you! Your message was saved.\nFile: {path}")
            self.clear_form()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save submission:\n{e}")

    def clear_form(self):
        """Clear all input fields."""
        self.name_var.set("")
        self.email_var.set("")
        self.message_text.delete("1.0", tk.END)
        self.name_entry.focus_set()

if __name__ == "__main__":
    root = tk.Tk()
    app = ContactForm(root)
    root.mainloop()
