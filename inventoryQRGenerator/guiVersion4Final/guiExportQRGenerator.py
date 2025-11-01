"""
QR Code Generator GUI Application

This script provides a simple GUI-based tool for generating QR codes
with serial number, product type (dropdown), and date of arrival.
It supports:
- QR generation and preview
- Logging to CSV
- Saving QR codes with custom filenames
- Exporting all saved QR codes as printable PDF stickers
"""

import os
import csv
import qrcode
from tkinter import *
from tkinter import messagebox, filedialog
from tkinter.ttk import Combobox
from datetime import datetime
from PIL import ImageTk, Image
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch

# Constants
QR_FOLDER = "qr_codes"
CSV_FILE = "products.csv"
PRODUCT_OPTIONS = ["Actuator", "Valve", "Solar Controller", "Arduino PLC"]

# Ensure output folder exists
os.makedirs(QR_FOLDER, exist_ok=True)

# GUI Setup
root = Tk()
root.title("QR Code Generator")
root.geometry("400x500")

# --- Helper Functions ---

def validate_input(serial, product, date):
    if not serial or not product or not date:
        messagebox.showerror("Input Error", "All fields are required.")
        return False
    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        messagebox.showerror("Input Error", "Date must be in YYYY-MM-DD format.")
        return False
    return True

def format_qr_data(serial, product, date):
    return f"Serial No.: {serial}\nProduct: {product}\nDate of Arrival: {date}"

def generate_qr_code(data, filename):
    qr = qrcode.QRCode(box_size=10, border=4)
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    img_path = os.path.join(QR_FOLDER, filename)
    img.save(img_path)
    return img_path

def log_to_csv(serial, product, date, filename):
    file_exists = os.path.isfile(CSV_FILE)
    with open(CSV_FILE, mode='a', newline='') as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Serial No", "Product Name", "Date of Arrival", "QR Filename"])
        writer.writerow([serial, product, date, filename])

def clear_inputs():
    serial_entry.delete(0, END)
    product_dropdown.set("")
    date_entry.delete(0, END)
    filename_entry.delete(0, END)
    qr_canvas.config(image='')

def show_qr_code(img_path):
    img = Image.open(img_path)
    img = img.resize((200, 200))
    tk_img = ImageTk.PhotoImage(img)
    qr_canvas.image = tk_img
    qr_canvas.config(image=tk_img)

def on_generate():
    serial = serial_entry.get().strip()
    product = product_dropdown.get().strip()
    date = date_entry.get().strip()
    filename = filename_entry.get().strip()

    if not filename.lower().endswith(".png"):
        filename += ".png"

    if not validate_input(serial, product, date):
        return

    data = format_qr_data(serial, product, date)
    img_path = generate_qr_code(data, filename)
    log_to_csv(serial, product, date, filename)
    show_qr_code(img_path)
    messagebox.showinfo("Success", f"QR Code saved as {filename}")

def export_stickers_to_pdf():
    if not os.path.exists(CSV_FILE):
        messagebox.showerror("Error", "No product log found.")
        return

    output_pdf = "qr_stickers.pdf"
    c = canvas.Canvas(output_pdf, pagesize=letter)
    width, height = letter

    sticker_w, sticker_h = 2.5 * inch, 2.5 * inch
    margin_x, margin_y = 0.5 * inch, 0.5 * inch
    x, y = margin_x, height - sticker_h - margin_y

    with open(CSV_FILE, newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            img_path = os.path.join(QR_FOLDER, row["QR Filename"])
            if not os.path.exists(img_path):
                continue

            c.drawImage(img_path, x, y, width=sticker_w, height=sticker_h)
            c.setFont("Helvetica", 8)
            c.drawString(x, y - 10, f"{row['Product Name']} | SN: {row['Serial No']}")

            x += sticker_w + 0.3 * inch
            if x + sticker_w > width:
                x = margin_x
                y -= sticker_h + 0.7 * inch

            if y < margin_y:
                c.showPage()
                x = margin_x
                y = height - sticker_h - margin_y

    c.save()
    messagebox.showinfo("Export Complete", f"Stickers saved to {output_pdf}")

# --- GUI Elements ---

Label(root, text="Serial Number:").grid(row=0, column=0, pady=5, sticky=W)
serial_entry = Entry(root, width=30)
serial_entry.grid(row=0, column=1)

Label(root, text="Product:").grid(row=1, column=0, pady=5, sticky=W)
product_dropdown = Combobox(root, values=PRODUCT_OPTIONS, state="readonly")
product_dropdown.grid(row=1, column=1)

Label(root, text="Date of Arrival (YYYY-MM-DD):").grid(row=2, column=0, pady=5, sticky=W)
date_entry = Entry(root, width=30)
date_entry.grid(row=2, column=1)

Label(root, text="Filename:").grid(row=3, column=0, pady=5, sticky=W)
filename_entry = Entry(root, width=30)
filename_entry.grid(row=3, column=1)

Button(root, text="Generate QR Code", command=on_generate).grid(row=4, columnspan=2, pady=10)
Button(root, text="Export Stickers to PDF", command=export_stickers_to_pdf).grid(row=5, columnspan=2, pady=5)
Button(root, text="Clear", command=clear_inputs).grid(row=6, columnspan=2, pady=5)

qr_canvas = Label(root)
qr_canvas.grid(row=7, columnspan=2, pady=10)

root.mainloop()