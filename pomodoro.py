import tkinter as tk
import winsound

class Pomodoro:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Pomodoro Timer")
        self.root.attributes("-topmost", True)
        self.root.attributes("-alpha", 0.8)
        self.root.geometry("150x150")
        self.root.overrideredirect(True)
        self.root.configure(bg='black')
        
        self.drag_start_x = 0
        self.drag_start_y = 0
        
        self.root.bind("<Button-1>", self.start_drag)
        self.root.bind("<B1-Motion>", self.do_drag)
        
        self.label = tk.Label(self.root, text="30:00", font=("Courier New", 24), bg='black', fg='green')
        self.label.pack()
        
        self.start_button = tk.Button(self.root, text="Start", command=self.start_timer, bg='black', fg='cyan', relief='flat')
        self.start_button.pack()
        
        self.reset_button = tk.Button(self.root, text="Reset", command=self.reset_timer, bg='black', fg='cyan', relief='flat')
        self.reset_button.pack()
        
        self.is_work = True
        self.work_time = 30 * 60
        self.break_time = 15 * 60
        self.time_left = self.work_time
        self.running = False
        
        self.total_loops = 3
        self.current_loop = 0
        
        self.settings_button = tk.Button(self.root, text="Settings", command=self.open_settings, bg='black', fg='cyan', relief='flat')
        self.settings_button.pack()
    
    def start_timer(self):
        if not self.running:
            self.current_loop = 0
            self.time_left = self.work_time
            self.is_work = True
            self.running = True
            self.update_timer()
    
    def update_timer(self):
        if self.running:
            if self.time_left > 0:
                mins, secs = divmod(self.time_left, 60)
                self.label.config(text=f"{mins:02d}:{secs:02d}", fg='green' if self.is_work else 'red')
                if secs == 5 and mins == 0 and not self.is_work:
                    winsound.MessageBeep(winsound.MB_ICONHAND)
                self.time_left -= 1
                self.root.after(1000, self.update_timer)
            else:
                if self.is_work:
                    winsound.MessageBeep(winsound.MB_OK)
                    self.current_loop += 1
                    if self.current_loop < self.total_loops:
                        self.is_work = False
                        self.time_left = self.break_time
                        mins, secs = divmod(self.time_left, 60)
                        self.label.config(text=f"{mins:02d}:{secs:02d}", fg='red')
                        self.root.after(1000, self.update_timer)
                    else:
                        self.running = False
                        self.label.config(text="Done!")
                else:
                    self.is_work = True
                    self.time_left = self.work_time
                    mins, secs = divmod(self.time_left, 60)
                    self.label.config(text=f"{mins:02d}:{secs:02d}", fg='green')
                    self.root.after(1000, self.update_timer)
    
    def reset_timer(self):
        self.running = False
        self.is_work = True
        self.current_loop = 0
        self.time_left = self.work_time
        mins, secs = divmod(self.time_left, 60)
        self.label.config(text=f"{mins:02d}:{secs:02d}", fg='green')
    
    def start_drag(self, event):
        self.drag_start_x = event.x_root - self.root.winfo_x()
        self.drag_start_y = event.y_root - self.root.winfo_y()
    
    def do_drag(self, event):
        x = event.x_root - self.drag_start_x
        y = event.y_root - self.drag_start_y
        self.root.geometry(f"+{x}+{y}")
    
    def open_settings(self):
        settings = tk.Toplevel(self.root)
        settings.title("Settings")
        settings.configure(bg='black')
        
        work_label = tk.Label(settings, text="Work (min):", bg='black', fg='cyan')
        work_label.pack()
        work_entry = tk.Entry(settings, bg='black', fg='cyan', insertbackground='cyan')
        work_entry.insert(0, str(self.work_time // 60))
        work_entry.pack()
        
        break_label = tk.Label(settings, text="Break (min):", bg='black', fg='cyan')
        break_label.pack()
        break_entry = tk.Entry(settings, bg='black', fg='cyan', insertbackground='cyan')
        break_entry.insert(0, str(self.break_time // 60))
        break_entry.pack()
        
        loop_label = tk.Label(settings, text="Loops:", bg='black', fg='cyan')
        loop_label.pack()
        loop_entry = tk.Entry(settings, bg='black', fg='cyan', insertbackground='cyan')
        loop_entry.insert(0, str(self.total_loops))
        loop_entry.pack()
        
        def save():
            try:
                self.work_time = int(work_entry.get()) * 60
                self.break_time = int(break_entry.get()) * 60
                self.total_loops = int(loop_entry.get())
                settings.destroy()
            except ValueError:
                pass
        
        ok_button = tk.Button(settings, text="OK", command=save, bg='black', fg='cyan', relief='flat')
        ok_button.pack()
        cancel_button = tk.Button(settings, text="Cancel", command=settings.destroy, bg='black', fg='cyan', relief='flat')
        cancel_button.pack()
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    p = Pomodoro()
    p.run()
