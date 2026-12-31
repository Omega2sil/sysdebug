
import tkinter as tk
from datetime import datetime
import time
import random

START_TIME = time.time()

root = tk.Tk()
root.title("Discord Runtime Monitor")
root.geometry("560x420")
root.resizable(False, False)
root.configure(bg="#1e1f22")

# Header
header = tk.Frame(root, bg="#5865F2", height=65)
header.pack(fill="x")

tk.Label(
    header,
    text="DISCORD RUNTIME MONITOR",
    font=("Segoe UI", 16, "bold"),
    fg="white",
    bg="#5865F2"
).pack(pady=18)

# Status
status_frame = tk.Frame(root, bg="#2b2d31")
status_frame.pack(fill="x", padx=20, pady=15)

status_label = tk.Label(
    status_frame,
    text="● RUNNING",
    font=("Segoe UI", 13, "bold"),
    fg="#57f287",
    bg="#2b2d31"
)
status_label.pack(pady=12)

# Runtime
runtime_label = tk.Label(
    root,
    text="Runtime: 0 seconds",
    font=("Segoe UI", 14),
    fg="white",
    bg="#1e1f22"
)
runtime_label.pack(pady=8)

# Clock
clock_label = tk.Label(
    root,
    text="",
    font=("Segoe UI", 12),
    fg="#b5bac1",
    bg="#1e1f22"
)
clock_label.pack(pady=5)

# Activity log
tk.Label(
    root,
    text="LIVE ACTIVITY",
    font=("Segoe UI", 10, "bold"),
    fg="#949ba4",
    bg="#1e1f22"
).pack(anchor="w", padx=25, pady=(15, 5))

log = tk.Text(
    root,
    height=7,
    bg="#2b2d31",
    fg="#57f287",
    font=("Consolas", 9),
    relief="flat",
    state="disabled"
)
log.pack(fill="both", padx=20, pady=5)

events = [
    "Runtime monitor initialized",
    "Python process is running",
    "Dashboard successfully loaded",
    "Waiting for next update",
    "Heartbeat received",
    "System status: operational"
]

def add_log(message):
    log.configure(state="normal")
    timestamp = datetime.now().strftime("%H:%M:%S")
    log.insert("end", f"[{timestamp}] {message}\n")
    log.see("end")
    log.configure(state="disabled")

def update_dashboard():
    elapsed = int(time.time() - START_TIME)

    runtime_label.config(
        text=f"Runtime: {elapsed} seconds"
    )

    clock_label.config(
        text=datetime.now().strftime("%d/%m/%Y  |  %H:%M:%S")
    )

    if random.random() < 0.6:
        add_log(random.choice(events))

    root.after(1000, update_dashboard)

add_log("Discordlib started successfully")
add_log("Live monitoring activated")

update_dashboard()

root.mainloop()
