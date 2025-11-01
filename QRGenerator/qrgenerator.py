import qrcode
ip_address = "limitlesspukin3.github.io/qrGenerator/"  # Replace with your actual local IP
url = f"http://{ip_address}"
img = qrcode.make(url)
img.save("business_card_qr.png")