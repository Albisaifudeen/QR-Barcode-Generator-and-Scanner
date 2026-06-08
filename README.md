# 📷 QR & Barcode Generator and Scanner

A simple and powerful web application built with Streamlit that allows users to:

* Generate QR Codes
* Generate Barcodes (Code128)
* Scan QR Codes from uploaded images
* Scan Barcodes from uploaded images
* Download generated QR Codes and Barcodes

This project uses Computer Vision techniques along with QR/Barcode encoding and decoding libraries to provide an easy-to-use interface for generating and reading machine-readable codes.

---

# Features

## QR Code Generator

* Generate QR Codes from text, URLs, IDs, or any custom content
* Download generated QR Codes as PNG images

## Barcode Generator

* Generate Code128 Barcodes
* Download generated Barcodes as PNG images

## QR/Barcode Scanner

* Upload images containing QR Codes or Barcodes
* Automatically detect and decode the content
* Supports multiple barcode formats through ZXing-C++

---

# Tech Stack

## Frontend

* Streamlit

## Computer Vision

* OpenCV

## QR Generation

* qrcode

## Barcode Generation

* python-barcode

## Barcode/QR Detection

* zxing-cpp

## Image Processing

* Pillow
* NumPy

---

# Project Structure

```text
qr_barcode_project/
│
├── app.py
├── requirements.txt
├── README.md
│
├── generators/
│   ├── qr_generator.py
│   └── barcode_generator.py
│
└──  scanners/
   ├── image_scanner.py
   └── webcam_scanner.py


```


## Clone Repository

```bash
git clone https://github.com/Albisaifudeen/QR-Barcode-Generator-and-Scanner.git

cd qr_barcode_project
```

## Create Virtual Environment

### Windows

```bash
python -m venv myvenv

myvenv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv myvenv

source myvenv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Run Application

```bash
streamlit run app.py
---

# Requirements

```txt
streamlit
opencv-python
numpy
qrcode
Pillow
python-barcode
zxing-cpp
```

---

# Supported Formats

## QR Codes

* URLs
* Text
* Email
* Phone Numbers
* Custom Strings

## Barcodes

* Code128

## Scanner Detection

* QR Code
* Code128
* EAN-8
* EAN-13
* UPC
* DataMatrix
* PDF417
* Additional formats supported by ZXing-C++

---

# Usage

## Generate QR Code

1. Open the QR Generator tab.
2. Enter text or URL.
3. Click Generate QR.
4. Download the generated image.

## Generate Barcode

1. Open the Barcode Generator tab.
2. Enter text.
3. Click Generate Barcode.
4. Download the generated image.

## Scan QR/Barcode

1. Open Scanner tab.
2. Upload image containing QR or Barcode.
3. Application automatically detects and displays content.


---

# Learning Outcomes

This project demonstrates:

* Computer Vision Fundamentals
* QR Code Generation
* Barcode Generation
* Image Processing
* Streamlit Application Development
* Python Packaging and Deployment
* OpenCV Integration
* ZXing Barcode Detection

---

# Deployment

The application can be deployed for free using:

* Streamlit Community Cloud
* Hugging Face Spaces

---

# Author

Albi S

GitHub: https://github.com/Albisaifudeen

---

# License

This project is released under the MIT License.

Feel free to use, modify, and distribute this project for educational and commercial purposes.
