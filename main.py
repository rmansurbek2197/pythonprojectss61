import tkinter as tk
from tkinter import messagebox
import time

class PomodoroTimer:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Pomodoro Timer")
        self.label = tk.Label(self.root, text="25:00", font=("Helvetica", 24))
        self.label.pack()
        self.seconds = 1500
        self.running = False
        self.break_time = False
        self.button = tk.Button(self.root, text="Start", command=self.start_timer)
        self.button.pack()
        self.reset_button = tk.Button(self.root, text="Reset", command=self.reset_timer)
        self.reset_button.pack()

    def start_timer(self):
        self.running = True
        self.button.config(text="Stop", command=self.stop_timer)
        self.update_timer()

    def stop_timer(self):
        self.running = False
        self.button.config(text="Start", command=self.start_timer)

    def reset_timer(self):
        self.running = False
        self.seconds = 1500
        self.break_time = False
        self.label.config(text="25:00")
        self.button.config(text="Start", command=self.start_timer)

    def update_timer(self):
        if self.running:
            minutes, seconds = divmod(self.seconds, 60)
            self.label.config(text=f"{minutes:02d}:{seconds:02d}")
            self.seconds -= 1
            if self.seconds < 0:
                if not self.break_time:
                    self.break_time = True
                    self.seconds = 300
                    messagebox.showinfo("Break Time", "Time for a break!")
                else:
                    self.break_time = False
                    self.seconds = 1500
                    messagebox.showinfo("Work Time", "Back to work!")
            self.root.after(1000, self.update_timer)

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    timer = PomodoroTimer()
    timer.run()