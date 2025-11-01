### 📦 `README.md`

```markdown
# QR Code Generator GUI

This is a desktop GUI application built with Python and Tkinter that allows users to generate and manage QR codes for product inventory. It supports serial number input, predefined product selection, arrival date entry, and batch sticker export.

---

## 🔧 Features

- Select product from a dropdown (Actuator, Valve, Solar Controller, Arduino PLC)
- Input serial number and date of arrival (YYYY-MM-DD format)
- Generate QR codes with embedded product data
- Preview and save QR images with custom filenames
- Log all entries into a CSV file
- Export all QR codes as printable sticker PDF (2.5\" x 2.5\" per label)

---

## 🖥️ Requirements

- Python 3.x
- [qrcode](https://pypi.org/project/qrcode/)
- [Pillow](https://pypi.org/project/Pillow/)
- [reportlab](https://pypi.org/project/reportlab/)

Install dependencies using:

```bash
pip install qrcode[pil] Pillow reportlab
```

---

## 🚀 How to Run

```bash
python exportPDFmultiQRGenerator.py
```

The GUI will launch allowing you to:
1. Select a product type
2. Enter a serial number and arrival date
3. Generate a QR code and save it
4. Export all saved QR codes into a printable PDF

---

## 📁 File Structure

```
project-folder/
│
├── exportPDFmultiQRGenerator.py      # Main application
├── qr_codes/                         # Folder to store generated QR PNGs
├── products.csv                      # Log of all saved entries
└── qr_stickers.pdf                   # Generated PDF with stickers
```

---

## 📄 Output CSV Format

| Serial No | Product Name | Date of Arrival | QR Filename |
|-----------|--------------|-----------------|-------------|

---

## 🧩 Future Improvements

- Table view for saved records
- Direct printing to label printers
- Import/export functionality
- Validation enhancements

---

## 🛠️ Author

Built by [Your Name] – Software Engineer & Automation Enthusiast  
```

Let me know if you'd like it tailored more for GitHub Pages, business branding, or project portfolio showcase style.