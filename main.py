from plyer import notification
import tkinter as tk
from tkinter import ttk
from pathlib import Path
import time

def send_reminder(title, message):
    notification.notify(
        title=title,
        message=message,
        app_icon='David-Goggins.ico',
        timeout=10 
    )

class ReminderApp:
    def __init__(self, root):
        self.root = root
        self.root.title("PingMe Reminder")
        self.root.geometry("300x200")
        
        # Initialize variables
        self.running = False
        self.state = {'i': 0}
        
        # Load messages
        self.load_messages()
        
        # Create GUI elements
        self.create_widgets()
        
    def load_messages(self):
        template_path = Path(__file__).with_name('template.txt')
        try:
            self.lines = [ln.strip() for ln in template_path.read_text(encoding='utf-8').splitlines() if ln.strip()]
        except FileNotFoundError:
            self.lines = ['Stay focused. Small steps compound.', "Breathe. You've got this."]
    
    def create_widgets(self):
        # Time interval frame
        interval_frame = ttk.LabelFrame(self.root, text="Reminder Interval", padding="10")
        interval_frame.pack(fill="x", padx=10, pady=5)
        
        # Interval input
        ttk.Label(interval_frame, text="Interval:").pack(side="left")
        self.interval_var = tk.StringVar(value="30")
        self.interval_entry = ttk.Entry(interval_frame, width=10, textvariable=self.interval_var)
        self.interval_entry.pack(side="left", padx=5)
        ttk.Label(interval_frame, text="seconds").pack(side="left")
        
        # Control buttons
        button_frame = ttk.Frame(self.root, padding="10")
        button_frame.pack(fill="x", padx=10, pady=5)
        
        self.start_button = ttk.Button(button_frame, text="Start", command=self.start_reminders)
        self.start_button.pack(side="left", padx=5, expand=True)
        
        self.stop_button = ttk.Button(button_frame, text="Stop", command=self.stop_reminders, state="disabled")
        self.stop_button.pack(side="left", padx=5, expand=True)
        
        # Status label
        self.status_var = tk.StringVar(value="Ready to start")
        self.status_label = ttk.Label(self.root, textvariable=self.status_var)
        self.status_label.pack(pady=10)
    
    def tick(self):
        if self.running:
            msg = self.lines[self.state['i'] % len(self.lines)]
            self.state['i'] += 1
            send_reminder(title='Reminder', message=msg)
    
    def start_reminders(self):
        try:
            interval = int(self.interval_var.get())
            if interval < 1:
                raise ValueError("Interval must be positive")
                
            self.running = True
            self.start_button.config(state="disabled")
            self.stop_button.config(state="normal")
            self.interval_entry.config(state="disabled")
            self.status_var.set(f"Running - Reminders every {interval} seconds")
            
            def schedule_next():
                if self.running:
                    self.tick()
                    self.root.after(interval * 1000, schedule_next)
            
            schedule_next()
            
        except ValueError as e:
            self.status_var.set("Error: Please enter a valid number of seconds")
    
    def stop_reminders(self):
        self.running = False
        self.start_button.config(state="normal")
        self.stop_button.config(state="disabled")
        self.interval_entry.config(state="normal")
        self.status_var.set("Stopped")

def main():
    root = tk.Tk()
    app = ReminderApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()