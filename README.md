# Image Encryption Tool using Pixel Manipulation (Python)

## 📌 Project Overview
This project is a Python-based image encryption and decryption tool that uses pixel-level manipulation to protect image data. The tool encrypts images by modifying their RGB pixel values using a symmetric key, making the image visually unreadable without the correct key.

The project is intended for educational purposes to demonstrate basic cybersecurity and cryptography concepts related to data confidentiality.

---

## 🔐 How It Works
An image is composed of pixels, and each pixel contains RGB (Red, Green, Blue) values. This tool applies an XOR operation between each pixel value and a secret key.

Encryption: Encrypted Pixel = Original Pixel XOR Key  
Decryption: Original Pixel = Encrypted Pixel XOR Key  

The same key is required for both encryption and decryption, demonstrating symmetric encryption.

---

## ✨ Features
- Encrypt and decrypt images using a secret key
- Pixel-level XOR encryption
- Supports common image formats (PNG, JPG, BMP, WEBP, TIFF)
- Preserves image file structure
- User-friendly command-line interface
- RGB conversion for format compatibility

---

## ▶️ Installation & Setup

```
pip install pillow
git clone https://github.com/Muhammadshibili/PRODIGY_CS_02.git
cd PRODIGY_CS_02
python image_encrypt.py
