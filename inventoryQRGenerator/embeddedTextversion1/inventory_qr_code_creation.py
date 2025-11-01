import qrcode
from datetime import datetime
import os


def validate_input(serial_no: str, product_name: str, date_of_arrival: str) -> bool:
    """Validates the input values."""
    if not serial_no.strip():
        raise ValueError("Serial number cannot be empty.")
    if not product_name.strip():
        raise ValueError("Product name cannot be empty.")
    
    try:
        # Validates the date format
        datetime.strptime(date_of_arrival, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Date of arrival must be in YYYY-MM-DD format.")
    
    return True


def format_qr_data(serial_no: str, product_name: str, date_of_arrival: str) -> str:
    """Formats data to be encoded in the QR code."""
    return f"Serial No: {serial_no}\nProduct Name: {product_name}\nDate of Arrival: {date_of_arrival}"


def generate_qr_code(data: str, output_path: str = "product_qr.png") -> None:
    """Generates a QR code from the data and saves it as an image."""
    qr = qrcode.QRCode(
        version=1,  # Automatic size
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=4
    )
    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img.save(output_path)
    print(f"QR code saved to {os.path.abspath(output_path)}")


def main():
    """Main function to execute the QR code generation."""
    try:
        # Sample input (could be replaced with user input or API integration)
        serial_no = "SN-20250422-001"
        product_name = "Smart Water Sensor"
        date_of_arrival = "2025-04-22"

        # Validate and format data
        if validate_input(serial_no, product_name, date_of_arrival):
            qr_data = format_qr_data(serial_no, product_name, date_of_arrival)
            generate_qr_code(qr_data)
    
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
