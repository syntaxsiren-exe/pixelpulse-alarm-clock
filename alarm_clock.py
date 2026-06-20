import tkinter as tk
from tkinter import messagebox
from datetime import datetime, timedelta
import threading
import time

try:
    import winsound
except:
    winsound = None


alarm_time = None
alarm_running = False


# ---------------------- Live Clock ----------------------

def update_clock():
    now = datetime.now()

    current_time = now.strftime("%I:%M:%S %p")
    current_date = now.strftime("%A, %d %B %Y")

    time_label.config(text=current_time)
    date_label.config(text=current_date)

    root.after(1000, update_clock)


# ---------------------- Set Alarm ----------------------

def set_alarm():
    global alarm_time

    hour = hour_entry.get()
    minute = minute_entry.get()

    if hour == "" or minute == "":
        messagebox.showerror(
            "Error",
            "Please enter hour and minute."
        )
        return

    try:
        alarm_time = f"{int(hour):02d}:{int(minute):02d}"

        alarm_label.config(
            text=f"Alarm Set for {alarm_time}"
        )

        threading.Thread(
            target=check_alarm,
            daemon=True
        ).start()

    except:
        messagebox.showerror(
            "Error",
            "Invalid time."
        )


# ---------------------- Check Alarm ----------------------

def check_alarm():
    global alarm_running

    while True:

        if alarm_time is None:
            break

        current = datetime.now().strftime("%H:%M")

        if current == alarm_time:

            alarm_running = True

            messagebox.showinfo(
                "Alarm",
                "⏰ Wake Up!"
            )

            while alarm_running:

                if winsound:
                    winsound.Beep(1000, 1000)

                time.sleep(1)

            break

        time.sleep(1)


# ---------------------- Stop Alarm ----------------------

def stop_alarm():
    global alarm_running
    alarm_running = False


# ---------------------- Snooze ----------------------

def snooze_alarm():
    global alarm_time

    if alarm_time:

        current = datetime.strptime(
            alarm_time,
            "%H:%M"
        )

        new_time = current + timedelta(minutes=5)

        alarm_time = new_time.strftime("%H:%M")

        alarm_label.config(
            text=f"Snoozed to {alarm_time}"
        )

        messagebox.showinfo(
            "Snooze",
            f"Alarm moved to {alarm_time}"
        )


# ---------------------- GUI ----------------------

root = tk.Tk()
root.title("⏰ PixelPulse Alarm Clock")
root.geometry("500x500")
root.config(bg="#1e1e2f")

title = tk.Label(
    root,
    text="⏰ PixelPulse Alarm Clock",
    font=("Helvetica", 22, "bold"),
    bg="#1e1e2f",
    fg="#00ffff"
)
title.pack(pady=15)


time_label = tk.Label(
    root,
    font=("Helvetica", 35, "bold"),
    bg="#1e1e2f",
    fg="white"
)
time_label.pack()


date_label = tk.Label(
    root,
    font=("Helvetica", 14),
    bg="#1e1e2f",
    fg="lightgray"
)
date_label.pack(pady=10)


frame = tk.Frame(
    root,
    bg="#1e1e2f"
)
frame.pack(pady=20)


tk.Label(
    frame,
    text="Hour",
    bg="#1e1e2f",
    fg="white"
).grid(row=0, column=0)

hour_entry = tk.Entry(
    frame,
    width=8,
    justify="center"
)
hour_entry.grid(row=1, column=0, padx=10)


tk.Label(
    frame,
    text="Minute",
    bg="#1e1e2f",
    fg="white"
).grid(row=0, column=1)

minute_entry = tk.Entry(
    frame,
    width=8,
    justify="center"
)
minute_entry.grid(row=1, column=1, padx=10)


tk.Button(
    root,
    text="Set Alarm",
    command=set_alarm,
    bg="#00b894",
    fg="white",
    width=20
).pack(pady=10)


tk.Button(
    root,
    text="Snooze (+5 mins)",
    command=snooze_alarm,
    bg="#0984e3",
    fg="white",
    width=20
).pack(pady=10)


tk.Button(
    root,
    text="Stop Alarm",
    command=stop_alarm,
    bg="#d63031",
    fg="white",
    width=20
).pack(pady=10)


alarm_label = tk.Label(
    root,
    text="No Alarm Set",
    font=("Helvetica", 14),
    bg="#1e1e2f",
    fg="#fdcb6e"
)
alarm_label.pack(pady=20)


update_clock()

root.mainloop()
