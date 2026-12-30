# AES Encryption and Decryption

A small Python program that encrypts and decrypts text using the Advanced Encryption Standard (AES). It has a simple Graphical User Interface (GUI) built with tkinter (Tk interface).

## Features

- Encrypt and decrypt text with your own key
- Key is hidden with asterisks (no key is hard-coded)
- Uses AES in EAX mode, so changed ciphertext is detected
- Error messages for an empty box, wrong key length or failed decryption

## Requirements

- Python 3
- tkinter (usually comes with Python)
- PyCryptodome

Install PyCryptodome with:

```
pip install pycryptodome
```

## How to run

Save the code as `aes_gui.py`, then run:

```
python aes_gui.py
```

## How to use

**To encrypt**

1. Type your message in the top box.
2. Enter a key that is exactly 16 bytes (16 ordinary characters).
3. Click **Encrypt**. The result appears in the bottom box.

**To decrypt**

1. Paste the encrypted text in the bottom box.
2. Enter the same key used to encrypt it.
3. Click **Decrypt**. The message appears in the top box.

## How it works

The output is Base64 text made of three parts joined together:

| Part | Size | Purpose |
| --- | --- | --- |
| Nonce (number used once) | 16 bytes | Makes each encryption different |
| Tag | 16 bytes | Checks the data was not changed |
| Ciphertext | Same as the message | The encrypted message |

A 16 byte key means this is AES with a 128-bit key (AES-128).

## Libraries used

| Library or function | What it does |
| --- | --- |
| `tkinter` | Builds the window, boxes and buttons |
| `messagebox.showerror` | Shows error pop-ups |
| `base64.b64encode` / `b64decode` | Converts bytes to text and back |
| `binascii.Error` | Catches badly formed Base64 |
| `AES.new` | Creates the cipher |
| `encrypt_and_digest` | Encrypts and makes the tag |
| `decrypt_and_verify` | Decrypts and checks the tag |

## Limitations

- The typed key is used directly. A Key Derivation Function (KDF) would be safer for passwords.
- Only works with text, not files.
- The key is not saved, so if you forget it the message cannot be recovered.

## Author

Wamusi Gratian Thaddeus, BSc Cyber Security and Digital Forensics, Victoria University, Kampala
