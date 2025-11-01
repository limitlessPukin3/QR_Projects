from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
import qrcode
import csv
from tkinter import Tk, Label, Entry, Button, messagebox, StringVar, OptionMenu
from PIL import Image, ImageTk
from datetime import datetime
import os

# pip install qrcode[pil]
# pip install reportlab

# Constants
PRODUCT_OPTIONS = ["Actuator", "Valve", "Solar Controller", "Arduino PLC"]
CSV_FILE = "products.csv"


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


def generate_qr_code(data: str, filename: str) -> str:
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=4
    )
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")

    output_folder = "qr_codes"
    os.makedirs(output_folder, exist_ok=True)
    full_path = os.path.join(output_folder, filename)
    img.save(full_path)
    return full_path


def log_to_csv(serial_no, product_name, date_of_arrival, filename):
    file_exists = os.path.isfile(CSV_FILE)
    with open(CSV_FILE, mode='a', newline='') as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Serial No", "Product Name", "Date of Arrival", "QR Filename", "Timestamp"])
        writer.writerow([serial_no, product_name, date_of_arrival, filename, datetime.now().isoformat()])


def on_generate():
    try:
        serial = serial_entry.get().strip()
        name = product_var.get()
        date = date_entry.get().strip()
        custom_name = filename_entry.get().strip()

        if validate_input(serial, name, date):
            data = format_qr_data(serial, name, date)

            if not custom_name:
                custom_name = f"{serial.replace(' ', '_')}.png"
            elif not custom_name.lower().endswith(".png"):
                custom_name += ".png"

            file_path = generate_qr_code(data, custom_name)
            log_to_csv(serial, name, date, custom_name)
            show_qr_code(file_path)

            clear_inputs()
            messagebox.showinfo("Success", f"QR Code saved as: {file_path}")

    except Exception as e:
        messagebox.showerror("Error", str(e))


def clear_inputs():
    serial_entry.delete(0, 'end')
    date_entry.delete(0, 'end')
    filename_entry.delete(0, 'end')
    product_var.set(PRODUCT_OPTIONS[0])


def show_qr_code(file_path):
    img = Image.open(file_path)
    img = img.resize((200, 200))
    img_tk = ImageTk.PhotoImage(img)
    qr_label.config(image=img_tk)
    qr_label.image = img_tk




def export_stickers_to_pdf():
    try:
        if not os.path.exists(CSV_FILE):
            messagebox.showerror("Error", "No product log found.")
            return

        output_pdf = "qr_stickers.pdf"
        c = canvas.Canvas(output_pdf, pagesize=letter)
        width, height = letter

        sticker_w, sticker_h = 2.5 * inch, 2.5 * inch
        margin_x, margin_y = 0.5 * inch, 0.5 * inch
        x, y = margin_x, height - sticker_h - margin_y
        stickers_per_page = 0

        with open(CSV_FILE, newline='') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                img_path = os.path.join("qr_codes", row["QR Filename"])
                if not os.path.exists(img_path):
                    continue

                c.drawImage(img_path, x, y, width=sticker_w, height=sticker_h)
                c.setFont("Helvetica", 8)
                c.drawString(x, y - 10, f"{row['Product Name']} | SN: {row['Serial No']}")
                stickers_per_page += 1

                x += sticker_w + 0.3 * inch
                if x + sticker_w > width:
                    x = margin_x
                    y -= sticker_h + 0.7 * inch

                if y < margin_y:
                    c.showPage()
                    x = margin_x
                    y = height - sticker_h - margin_y
                    stickers_per_page = 0

        c.save()
        messagebox.showinfo("Success", f"Stickers exported to {output_pdf}")

    except Exception as e:
        messagebox.showerror("Error", str(e))



# GUI Setup
root = Tk()
root.title("QR Code Generator - Product Logger")

Label(root, text="Serial No:").grid(row=0, column=0, padx=10, pady=5, sticky="e")
serial_entry = Entry(root, width=30)
serial_entry.grid(row=0, column=1)

Label(root, text="Product Name:").grid(row=1, column=0, padx=10, pady=5, sticky="e")
product_var = StringVar(value=PRODUCT_OPTIONS[0])
product_menu = OptionMenu(root, product_var, *PRODUCT_OPTIONS)
product_menu.config(width=27)
product_menu.grid(row=1, column=1)

Label(root, text="Date of Arrival (YYYY-MM-DD):").grid(row=2, column=0, padx=10, pady=5, sticky="e")
date_entry = Entry(root, width=30)
date_entry.grid(row=2, column=1)

Label(root, text="Custom Filename (optional):").grid(row=3, column=0, padx=10, pady=5, sticky="e")
filename_entry = Entry(root, width=30)
filename_entry.grid(row=3, column=1)

generate_button = Button(root, text="Generate QR Code", command=on_generate)
generate_button.grid(row=4, columnspan=2, pady=10)

qr_label = Label(root)
qr_label.grid(row=5, columnspan=2, pady=10)

export_pdf_button = Button(root, text="Export Stickers to PDF", command=export_stickers_to_pdf)
export_pdf_button.grid(row=6, columnspan=2, pady=5)


root.mainloop()