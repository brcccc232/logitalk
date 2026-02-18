import customtkinter as ctk
from tkinter import messagebox

from pyexpat.errors import messages

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")
win = ctk.CTk()
win.title("reestr")
win.geometry("340x380")
win.resizable(False, False)
title_label  =ctk.CTkLabel(win, text="Vhid v Logitalk", font=ctk.CTkFont(size=22, weight="bold"))
title_label.pack(pady=(40, 20))
entry_name = ctk.CTkEntry(win, placeholder_text="vvedit imia", width=240, height=35)
entry_name.pack(pady=10)
entry_host = ctk.CTkEntry(win, placeholder_text="host", width=240, height=35)
entry_host.pack(pady=10)
entry_port = ctk.CTkEntry(win, placeholder_text="port", width=240, height=35)
entry_port.pack(pady=10)
def register():
    name = entry_name.get().strip()
    host = entry_host.get().strip()
    port = entry_port.get().strip()
    if not name or not host or not port:
        messagebox.showwarning("pomilka", "polia")
        return
    messagebox.showinfo("ispih", f"reestr zavershena!\n\nImia: {name}\nHost: {host}\nPort: {port}")
register_btn = ctk.CTkButton(win, text="zareestr", command = register, width=180, height=35)
register_btn.pack(pady=(20, 10))
win.mainloop()
