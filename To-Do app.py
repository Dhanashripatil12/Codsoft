import tkinter as tk
from tkinter import ttk, messagebox
from ttkbootstrap import Style
import json

class TaskManagerApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Todo List App")
        self.geometry("400x400")
        style = Style(theme="flatly")
        style.configure("Custon.TEntry", foreground="gray")

    
        self.input_field = ttk.Entry(self, font=(
            "TkDefaultFont", 16), width=30, style="Custon.TEntry")
        self.input_field.pack(pady=10)

        
        self.input_field.insert(0, "Enter your todo here...")

        self.input_field.bind("<FocusIn>", self.clear_placeholder)
        
        self.input_field.bind("<FocusOut>", self.restore_placeholder)

        
        ttk.Button(self, text="Add", command=self.add_task).pack(pady=5)

    
        self.items_display = tk.Listbox(self, font=(
            "TkDefaultFont", 16), height=10, selectmode=tk.NONE)
        self.items_display.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)


        ttk.Button(self, text="Done", style="success.TButton",
                   command=self.mark_done).pack(side=tk.LEFT, padx=10, pady=10)
        ttk.Button(self, text="Delete", style="danger.TButton",
                   command=self.delete_task).pack(side=tk.RIGHT, padx=10, pady=10)
        
        
        ttk.Button(self, text="View Stats", style="info.TButton",
                   command=self.view_stats).pack(side=tk.BOTTOM, pady=10)
        
        self.load_tasks()
    
    def view_stats(self):
        completed = 0
        total = self.items_display.size()
        for i in range(total):
            if self.items_display.itemcget(i, "fg") == "green":
                completed += 1
        messagebox.showinfo("Task Statistics", f"Total tasks: {total}\nCompleted tasks: {completed}")

    def add_task(self):
        item = self.input_field.get()
        if item != "Enter your todo here...":
            self.items_display.insert(tk.END, item)
            self.items_display.itemconfig(tk.END, fg="orange")
            self.input_field.delete(0, tk.END)
            self.save_tasks()

    def mark_done(self):
        selection = self.items_display.curselection()
        if selection:
            self.items_display.itemconfig(selection, fg="green")
            self.save_tasks()
    
    def delete_task(self):
        selection = self.items_display.curselection()
        if selection:
            self.items_display.delete(selection)
            self.save_tasks()
    
    def clear_placeholder(self, event):
        if self.input_field.get() == "Enter your todo here...":
            self.input_field.delete(0, tk.END)
            self.input_field.configure(style="TEntry")

    def restore_placeholder(self, event):
        if self.input_field.get() == "":
            self.input_field.insert(0, "Enter your todo here...")
            self.input_field.configure(style="Custom.TEntry")

    def load_tasks(self):
        try:
            with open("tasks.json", "r") as f:
                items = json.load(f)
                for item in items:
                    self.items_display.insert(tk.END, item["text"])
                    self.items_display.itemconfig(tk.END, fg=item["color"])
        except FileNotFoundError:
            pass
    
    def save_tasks(self):
        items = []
        for i in range(self.items_display.size()):
            text = self.items_display.get(i)
            color = self.items_display.itemcget(i, "fg")
            items.append({"text": text, "color": color})
        with open("tasks.json", "w") as f:
            json.dump(items, f)

if __name__ == '__main__':
    app = TaskManagerApp()
    app.mainloop()