import tkinter as tk
from tkinter import filedialog, messagebox
import qrcode
from PIL import Image, ImageTk

# ---------- Generate QR ----------
def generate_qr(event=None):
    data = entry.get().strip()

    if not data:
        messagebox.showwarning("Error", "Enter text or URL")
        return

    qr = qrcode.QRCode(
        version=None,
        box_size=10,
        border=2
    )
    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img.save("temp_qr.png")

    show_qr("temp_qr.png")


def show_qr(path):
    img = Image.open(path)
    img = img.resize((230, 230))
    img_tk = ImageTk.PhotoImage(img)

    qr_label.config(image=img_tk)
    qr_label.image = img_tk


def save_qr():
    data = entry.get().strip()

    if not data:
        messagebox.showwarning("Error", "Nothing to save")
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[("PNG file", "*.png")]
    )

    if file_path:
        qr = qrcode.make(data)
        qr.save(file_path)
        messagebox.showinfo("Saved", "QR Code saved successfully ✔")


# ---------- Window ----------
window = tk.Tk()
window.title("QR Code Generator")
window.geometry("500x580")
window.configure(bg="#121212")
window.resizable(False, False)

# ---------- Card ----------
card = tk.Frame(window, bg="#1e1e1e", bd=0)
card.place(relx=0.5, rely=0.5, anchor="center", width=420, height=500)

# ---------- Title ----------
title = tk.Label(
    card,
    text="QR Code Generator",
    font=("Segoe UI", 20, "bold"),
    bg="#1e1e1e",
    fg="white"
)
title.pack(pady=25)

# ---------- Entry ----------
entry = tk.Entry(
    card,
    font=("Segoe UI", 12),
    bg="#2a2a2a",
    fg="white",
    insertbackground="white",
    bd=0,
    width=30,
    justify="center"
)
entry.pack(pady=10, ipady=8)
entry.focus()

# Enter = Generate
window.bind("<Return>", generate_qr)

# ---------- Generate Button ----------
generate_btn = tk.Button(
    card,
    text="Generate QR",
    font=("Segoe UI", 11, "bold"),
    bg="#2d89ef",
    fg="white",
    activebackground="#1b5fbf",
    bd=0,
    width=20,
    height=2,
    cursor="hand2",
    command=generate_qr
)
generate_btn.pack(pady=15)

# ---------- Save Button ----------
save_btn = tk.Button(
    card,
    text="Save QR",
    font=("Segoe UI", 11),
    bg="#3a3a3a",
    fg="white",
    activebackground="#555555",
    bd=0,
    width=20,
    height=2,
    cursor="hand2",
    command=save_qr
)
save_btn.pack(pady=5)

# ---------- QR Display ----------
qr_label = tk.Label(card, bg="#1e1e1e")
qr_label.pack(pady=25)

window.mainloop()
