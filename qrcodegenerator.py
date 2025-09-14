import qrcode

data = input(("Enter the text or URL you want to encode in the QR code here: ")).strip()
filename = input("Enter the filename to save the QR code (e.g., 'qrcode.png'): ").strip()

qr = qrcode.QRCode(box_size=10, border=4)
qr.add_data(data)
image = qr.make_image(fill_color="black", back_color="white")
image.save(filename)
print(f"QR code saved as {filename}")   