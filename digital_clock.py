import tkinter as tk
from tkinter import font
from datetime import datetime
import pytz

class DigitalClockApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Digital Clock - Multiple Time Zones")
        self.root.geometry("800x500")
        self.root.configure(bg="#1a1a1a")
        
        # Define time zones to display
        self.timezones = [
            ("UTC", "UTC"),
            ("EST", "US/Eastern"),
            ("CST", "US/Central"),
            ("MST", "US/Mountain"),
            ("PST", "US/Pacific"),
            ("GMT", "Europe/London"),
            ("IST", "Asia/Kolkata"),
            ("JST", "Asia/Tokyo"),
            ("AEST", "Australia/Sydney"),
        ]
        
        # Create main frame
        main_frame = tk.Frame(root, bg="#1a1a1a")
        main_frame.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)
        
        # Title
        title_font = font.Font(family="Helvetica", size=24, weight="bold")
        title = tk.Label(main_frame, text="World Clock", font=title_font, fg="#00ff00", bg="#1a1a1a")
        title.pack(pady=10)
        
        # Create a frame for all clocks
        clocks_frame = tk.Frame(main_frame, bg="#1a1a1a")
        clocks_frame.pack(fill=tk.BOTH, expand=True)
        
        # Store clock labels for updating
        self.clock_labels = []
        
        # Create clock display for each timezone
        for tz_name, tz_code in self.timezones:
            clock_frame = tk.Frame(clocks_frame, bg="#2a2a2a", relief=tk.RAISED, bd=2)
            clock_frame.pack(fill=tk.X, pady=5)
            
            # Timezone label
            tz_label_font = font.Font(family="Helvetica", size=12, weight="bold")
            tz_label = tk.Label(clock_frame, text=tz_name, font=tz_label_font, fg="#00ff00", bg="#2a2a2a", width=10)
            tz_label.pack(side=tk.LEFT, padx=10, pady=10)
            
            # Time display
            time_label_font = font.Font(family="Courier New", size=20, weight="bold")
            time_label = tk.Label(clock_frame, text="", font=time_label_font, fg="#00ff00", bg="#2a2a2a")
            time_label.pack(side=tk.LEFT, padx=20, pady=10)
            
            # Date display
            date_label_font = font.Font(family="Helvetica", size=10)
            date_label = tk.Label(clock_frame, text="", font=date_label_font, fg="#888888", bg="#2a2a2a")
            date_label.pack(side=tk.LEFT, padx=10, pady=10)
            
            self.clock_labels.append((tz_code, time_label, date_label))
        
        # Start the clock update
        self.update_clocks()
    
    def update_clocks(self):
        """Update all clock displays"""
        for tz_code, time_label, date_label in self.clock_labels:
            try:
                # Get current time in the timezone
                tz = pytz.timezone(tz_code)
                current_time = datetime.now(tz)
                
                # Format time (HH:MM:SS)
                time_str = current_time.strftime("%H:%M:%S")
                time_label.config(text=time_str)
                
                # Format date (YYYY-MM-DD)
                date_str = current_time.strftime("%Y-%m-%d")
                date_label.config(text=date_str)
            except Exception as e:
                time_label.config(text="Error")
                date_label.config(text=str(e))
        
        # Schedule next update (every 1000ms = 1 second)
        self.root.after(1000, self.update_clocks)

def main():
    root = tk.Tk()
    app = DigitalClockApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
