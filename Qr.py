import qrcode

url = input ("Enter the URL to generate QR code: ") .strip()
file_path = "" #Please enter the file path to save the QR code image:

qr = qrcode.QRCode()
qr.add_data(url)

img = qr.make_image()
img.save(file_path)

print(f"QR code saved to")