from tkinter import *
from tkinter import messagebox
import base64
import binascii

#pycryptodome
from Crypto.Cipher import AES  

window = Tk()
window.title("AES Encryption and Decryption")
window.geometry("500x450")
window.configure(bg="#f0f0f0")

#a labelled box for the plaintext, one for the key hide characters, and one for the ciphertext
plaintext_label = Label(window, text="Plaintext / Decrypted text:", bg="#f0f0f0")
plaintext_label.pack(pady=10)
plaintext_text = Text(window, height=5, width=50)
plaintext_text.pack(pady=10)

key_label = Label(window, text="Key:", bg="#f0f0f0")
key_label.pack(pady=10)
key_entry = Entry(window, width=50, show="*")
key_entry.pack(pady=10)

ciphertext_label = Label(
    window,
    text="Ciphertext (paste encrypted text here):",
    bg="#f0f0f0"
)
ciphertext_label.pack(pady=10)
ciphertext_text = Text(window, height=5, width=50)
ciphertext_text.pack(pady=10)

#buttons for encryption and decryption

#encryption function & button
def encryption_btn():
    key = read_key()
    if key is None:
        return

    plaintext = plaintext_text.get("1.0", "end-1c").encode("utf-8")
    if not plaintext:
        messagebox.showerror("Empty Plaintext", "Enter text to encrypt.")
        return

    cipher = AES.new(key, AES.MODE_EAX)
    ciphertext, tag = cipher.encrypt_and_digest(plaintext)
    encrypted_data = base64.b64encode(
        cipher.nonce + tag + ciphertext
    ).decode("ascii")

    ciphertext_text.delete("1.0", "end")
    ciphertext_text.insert("1.0", encrypted_data)

#butto encrypt
encryption_btn_widget = Button(
    window,
    text="Encrypt",
    command=encryption_btn
)

encryption_btn_widget.pack()

#decryption function & button
def decryption_btn():
    key = read_key()
    if key is None:
        return

    encrypted_text = ciphertext_text.get("1.0", "end-1c").strip()
    if not encrypted_text:
        messagebox.showerror("Empty Ciphertext", "Enter text to decrypt.")
        return

    try:
        encrypted_data = base64.b64decode(encrypted_text)
        nonce = encrypted_data[:16]
        tag = encrypted_data[16:32]
        ciphertext = encrypted_data[32:]

        cipher = AES.new(key, AES.MODE_EAX, nonce=nonce)
        plaintext = cipher.decrypt_and_verify(ciphertext, tag)
    except (binascii.Error, ValueError, UnicodeDecodeError):
        messagebox.showerror(
            "Decryption Failed",
            "The ciphertext is invalid or the key is incorrect."
        )
        return

    plaintext_text.delete("1.0", "end")
    plaintext_text.insert("1.0", plaintext.decode("utf-8"))

#button decypt
decryption_btn_widget = Button(
    window,
    text="Decrypt",
    command=decryption_btn
)
decryption_btn_widget.pack()


# a function that reads the key box 
def read_key():
    key_text = key_entry.get()
    key_bytes = key_text.encode("utf-8")

    if len(key_bytes) != 16:
        messagebox.showerror(
            "Invalid Key",
            "The key must be 16 bytes long."
        )
        return None

    return key_bytes

window.mainloop()