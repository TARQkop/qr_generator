# QR Code Generator (Qr.py) ✅

A small script to generate a QR code image from a URL using the `qrcode` Python library.

---

## Requirements 🔧
- Python 3.x
- Install required packages:

```
pip install qrcode pillow
```

> Note: `pillow` is required for image handling.

---

## Usage 💡
1. Open a terminal in the project folder.
2. Run the script:

```
python Qr.py
```

3. Enter the URL when prompted.
4. Make sure to provide an output file path (for example `qr.png`) so the image can be saved.

---

## Code notes ⚠️
In the current `Qr.py`, this line is present:

```python
file_path = ""  #Please enter the file path to save the QR code image:
```

For a better user experience you can either prompt the user for the output filename or use a sensible default. Suggested change:

```python
file_path = input("Enter output file path (e.g., qr.png): ").strip()
```

Also the final print statement is incomplete; update it to show the saved path:

```python
print(f"QR code saved to {file_path}")
```

---

## Quick example ✨
- Enter `https://example.com` as the URL and `qr.png` as the filename.
- The QR image will be saved as `qr.png` in the current folder.

---

If you want, I can also update `Qr.py` to ask for the output filename and print a complete confirmation message. ✅