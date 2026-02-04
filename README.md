# Secure Image Steganography

A Python-based desktop application that allows you to hide encrypted messages inside PNG images using Least Significant Bit (LSB) substitution and Fernet (AES-256) encryption.

## Features

- **AES-256 Encryption:** Messages are encrypted before being hidden.
- **Password-Based Randomization:** The pixels used to hide data are shuffled based on your password, making detection significantly harder.
- **LSB Encoding:** Uses the Least Significant Bit of the Red channel for minimal visual impact.
- **Image Preview:** See the image before you process it.
- **Secure Length Header:** Uses a 32-bit header to ensure perfect extraction every time.

## Installation

- **Clone the repository:**
   git clone <https://github.com/ChukwuemekaAgu/secure-image-steganography.git>
   cd secure-image-steganography

- **Install dependencies:**
    pip install -r requirements.txt

- **Run the application:**
    python main.py

- **How to Use**
    Select Image: Choose a source .png image.
    Encode: Enter your secret message and a strong password. Click "Encode & Save" to create a new image.
    Decode: Select the encoded image, enter the password used, and click "Decode Image".

- **Security Note**
    This application uses the password as a seed for pixel shuffling. Do not lose your password. There is no "recovery" or "backdoor" to retrieve messages if the password is lost.

- **License**
    MIT License
