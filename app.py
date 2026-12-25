import tkinter as tk
from tkinter import messagebox

# --- Window Setup ---
root = tk.Tk()
root.title("Edge App")
root.geometry("420x740")


# --- Functions ---
def set_canvas_status(color, label):
    canvas.delete("all")
    canvas.create_oval(8, 7, 22, 21, fill=color, outline="")
    canvas.create_text(72, 14, text=label)


def on_signin():
    user = username.get().strip()
    pwd = password.get().strip()
    if not user or not pwd:
        messagebox.showwarning("Missing Info", "Please enter username and password.")
        return

    selected = skills_box.curselection()
    skills = ", ".join(skills_box.get(i) for i in selected) if selected else "None"
    notes = notes_box.get("1.0", tk.END).strip() or "None"

    summary = (
        f"User: {user}\n"
        f"Alerts: {'On' if alerts_var.get() else 'Off'}\n"
        f"Mode: {mode_var.get()}\n"
        f"Campus: {campus_var.get()}\n"
        f"Retries: {retries_spin.get()}\n"
        f"Timeout: {timeout_scale.get()}s\n"
        f"Skills: {skills}\n"
        f"Notes: {notes}"
    )
    messagebox.showinfo("Sign In Summary", summary)

    status_msg.config(text=f"Signed in as {user} ({mode_var.get()})")
    info_label.config(text=f"Active: {user} | {campus_var.get()}")
    set_canvas_status("green", "Online")


def on_signup():
    user = username.get().strip() or "New User"
    status_msg.config(text=f"Account created for {user}.")
    info_label.config(text=f"Registered: {user} | {campus_var.get()}")
    set_canvas_status("blue", "Registered")


def on_clear():
    username.delete(0, tk.END)
    password.delete(0, tk.END)
    notes_box.delete("1.0", tk.END)
    skills_box.selection_clear(0, tk.END)
    status_msg.config(text="Fields cleared.")
    info_label.config(text="Status: Idle")
    set_canvas_status("gray", "Idle")


def toggle_alerts():
    state = "enabled" if alerts_var.get() else "disabled"
    info_label.config(text=f"Status: Alerts {state}")


# --- Starter Class Code ---
tk.Label(root, text="Edge").pack()

tk.Label(root, text="Username").pack()
username = tk.Entry(root)
username.pack()

tk.Label(root, text="Password").pack()
password = tk.Entry(root, show="*")
password.pack()

tk.Button(root, text="Sign IN", command=on_signin).pack()
tk.Button(root, text="Sign UP", command=on_signup).pack()

# --- 10 New Widgets ---

# 1. Checkbutton
alerts_var = tk.BooleanVar(value=True)
tk.Checkbutton(root, text="Enable Alerts", variable=alerts_var, command=toggle_alerts).pack()

# 2. Radiobutton (shared StringVar)
mode_var = tk.StringVar(value="Standard")
tk.Radiobutton(root, text="Standard", variable=mode_var, value="Standard").pack()
tk.Radiobutton(root, text="Developer", variable=mode_var, value="Developer").pack()

# 3. OptionMenu
campus_var = tk.StringVar(value="Lahore")
tk.OptionMenu(root, campus_var, "Lahore", "Islamabad", "Karachi").pack()

# 4. Spinbox
tk.Label(root, text="Max Retries").pack()
retries_spin = tk.Spinbox(root, from_=1, to=10, width=10)
retries_spin.pack()

# 5. Scale
tk.Label(root, text="Timeout (sec)").pack()
timeout_scale = tk.Scale(root, from_=5, to=60, orient="horizontal")
timeout_scale.pack()

# 6. Listbox
tk.Label(root, text="Select Skills").pack()
skills_box = tk.Listbox(root, height=3, selectmode=tk.MULTIPLE)
for item in ["Python", "Git", "Tkinter", "Linux"]:
    skills_box.insert(tk.END, item)
skills_box.pack()

# 7. Text
tk.Label(root, text="Notes").pack()
notes_box = tk.Text(root, height=3, width=28)
notes_box.pack()

# 8. Message
status_msg = tk.Message(root, text="Ready to sign in.", width=320)
status_msg.pack()

# 9. Canvas
canvas = tk.Canvas(root, width=130, height=28, bg="white", highlightthickness=1)
canvas.pack()
set_canvas_status("gray", "Idle")

# 10. LabelFrame
info_frame = tk.LabelFrame(root, text="Live Status", padx=10)
info_label = tk.Label(info_frame, text="Status: Idle")
info_label.pack()
tk.Button(info_frame, text="Clear Form", command=on_clear).pack()
info_frame.pack()

root.mainloop()