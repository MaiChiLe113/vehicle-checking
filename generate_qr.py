"""
Generate QR code images for each vehicle.
Run from the project root:  python generate_qr.py
Output: qrcodes/VH-001.png, qrcodes/VH-002.png
"""

import os
import qrcode
from qrcode.image.styledpil import StyledPilImage
from PIL import Image, ImageDraw, ImageFont

OUTPUT_DIR = "qrcodes"

VEHICLES = [
    {"license_plate": "VH-001", "vehicle_name": "Toyota Camry"},
    {"license_plate": "VH-002", "vehicle_name": "Honda Civic"},
]


def generate(license_plate: str, vehicle_name: str):
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )
    qr.add_data(license_plate)
    qr.make(fit=True)

    qr_img = qr.make_image(fill_color="black", back_color="white").convert("RGB")

    # Add label below the QR code
    qr_w, qr_h = qr_img.size
    label_height = 60
    final_img = Image.new("RGB", (qr_w, qr_h + label_height), "white")
    final_img.paste(qr_img, (0, 0))

    draw = ImageDraw.Draw(final_img)
    try:
        font_large = ImageFont.truetype("arial.ttf", 20)
        font_small = ImageFont.truetype("arial.ttf", 14)
    except IOError:
        font_large = ImageFont.load_default()
        font_small = font_large

    # Vehicle name line
    text1 = vehicle_name
    bbox1 = draw.textbbox((0, 0), text1, font=font_large)
    w1 = bbox1[2] - bbox1[0]
    draw.text(((qr_w - w1) / 2, qr_h + 6), text1, fill="black", font=font_large)

    # License plate line
    text2 = license_plate
    bbox2 = draw.textbbox((0, 0), text2, font=font_small)
    w2 = bbox2[2] - bbox2[0]
    draw.text(((qr_w - w2) / 2, qr_h + 34), text2, fill="#555555", font=font_small)

    path = os.path.join(OUTPUT_DIR, f"{license_plate}.png")
    final_img.save(path)
    print(f"  Saved: {path}  ({license_plate} = {vehicle_name})")


if __name__ == "__main__":
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    print(f"Generating QR codes in ./{OUTPUT_DIR}/")
    for v in VEHICLES:
        generate(v["license_plate"], v["vehicle_name"])
    print("Done. Open the PNG files and scan them with your phone.")
