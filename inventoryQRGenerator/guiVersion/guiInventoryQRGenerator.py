import qrcode
from tkinter import Tk, Label, Entry, Button, messagebox
from PIL import Image, ImageTk
from datetime import datetime
import os


def validate_input(serial_no: str, product_name: str, date_of_arrival: str) -> bool:
    if not serial_no.strip():
        raise ValueError("Serial number cannot be empty.")
    if not product_name.strip():
        raise ValueError("Product name cannot be empty.")
    try:
        datetime.strptime(date_of_arrival, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Date must be in YYYY-MM-DD format.")
    return True


def format_qr_data(serial_no: str, product_name: str, date_of_arrival: str) -> str:
    return f"Serial No: {serial_no}\nProduct Name: {product_name}\nDate of Arrival: {date_of_arrival}"


def generate_qr_code(data: str, filename: str = "product_qr.png") -> str:
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=4
    )
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    img.save(filename)
    return filename


def on_generate():
    try:
        serial = serial_entry.get()
        name = name_entry.get()
        date = date_entry.get()

        if validate_input(serial, name, date):
            data = format_qr_data(serial, name, date)
            file_path = generate_qr_code(data)
            show_qr_code(file_path)
    except Exception as e:
        messagebox.showerror("Error", str(e))


def show_qr_code(file_path):
    img = Image.open(file_path)
    img = img.resize((200, 200))
    img_tk = ImageTk.PhotoImage(img)
    qr_label.config(image=img_tk)
    qr_label.image = img_tk


# GUI Setup
root = Tk()
root.title("QR Code Generator")

Label(root, text="Serial No:").grid(row=0, column=0, padx=10, pady=5, sticky="e")
serial_entry = Entry(root, width=30)
serial_entry.grid(row=0, column=1)

Label(root, text="Product Name:").grid(row=1, column=0, padx=10, pady=5, sticky="e")
name_entry = Entry(root, width=30)
name_entry.grid(row=1, column=1)

Label(root, text="Date of Arrival (YYYY-MM-DD):").grid(row=2, column=0, padx=10, pady=5, sticky="e")
date_entry = Entry(root, width=30)
date_entry.grid(row=2, column=1)

generate_button = Button(root, text="Generate QR Code", command=on_generate)
generate_button.grid(row=3, columnspan=2, pady=10)

qr_label = Label(root)
qr_label.grid(row=4, columnspan=2, pady=10)

root.mainloop()
