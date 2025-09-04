#!/usr/bin/env python
# coding: utf-8

# ### HIT137 Q1: Encryption / Decryption

# In[16]:


import os

# === FILE PATHS ===
BASE_PATH = r"C:\Downloads\HIT137_Assignment 2"
RAW_FILE = os.path.join(BASE_PATH, "raw_text.txt")
ENCRYPTED_FILE = os.path.join(BASE_PATH, "encrypted_text.txt")
DECRYPTED_FILE = os.path.join(BASE_PATH, "decrypted_text.txt")

# === SHIFT HELPERS ===
def shift_lower(c, shift):
    return chr((ord(c) - ord('a') + shift) % 26 + ord('a'))

def shift_upper(c, shift):
    return chr((ord(c) - ord('A') + shift) % 26 + ord('A'))

# === ENCRYPTION ===
def encrypt_char(c, shift1, shift2):
    if c.islower():
        if 'a' <= c <= 'm':
            return shift_lower(c, shift1 * shift2)
        elif 'n' <= c <= 'z':
            return shift_lower(c, -(shift1 + shift2))
    elif c.isupper():
        if 'A' <= c <= 'M':
            return shift_upper(c, -shift1)
        elif 'N' <= c <= 'Z':
            return shift_upper(c, shift2 ** 2)
    return c

# === DECRYPTION ===
def decrypt_char(c, shift1, shift2):
    if c.islower():
        if 'a' <= c <= 'm':
            return shift_lower(c, -(shift1 * shift2))
        elif 'n' <= c <= 'z':
            return shift_lower(c, shift1 + shift2)
    elif c.isupper():
        if 'A' <= c <= 'M':
            return shift_upper(c, shift1)
        elif 'N' <= c <= 'Z':
            return shift_upper(c, -(shift2 ** 2))
    return c

# === PROCESSING FUNCTIONS ===
def read_or_create_raw():
    """Read RAW_FILE or create default if missing."""
    if not os.path.exists(RAW_FILE):
        with open(RAW_FILE, "w", encoding="utf-8") as f:
            f.write("Hello HIT137, student of the assignment.")
    with open(RAW_FILE, "r", encoding="utf-8") as f:
        return f.read()

def encrypt_text(text, s1, s2):
    return ''.join(encrypt_char(ch, s1, s2) for ch in text)

def decrypt_text(text, s1, s2):
    return ''.join(decrypt_char(ch, s1, s2) for ch in text)

def save_file(path, content):
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

def verify_files():
    with open(RAW_FILE, "r", encoding="utf-8") as f1, \
         open(DECRYPTED_FILE, "r", encoding="utf-8") as f2:
        if f1.read() == f2.read():
            print("✔ Verification passed – decrypted text matches original.")
        else:
            print("✘ Verification failed – mismatch detected.")

# === MAIN EXECUTION ===
if __name__ == "__main__":
    print("=== HIT137 Q1 ===")
    s1 = int(input("Shift 1: "))
    s2 = int(input("Shift 2: "))

    raw_text = read_or_create_raw()

    encrypted_text = encrypt_text(raw_text, s1, s2)
    save_file(ENCRYPTED_FILE, encrypted_text)
    print("\n[Encrypted Output]")
    print(encrypted_text)

    decrypted_text = decrypt_text(encrypted_text, s1, s2)
    save_file(DECRYPTED_FILE, decrypted_text)
    print("\n[Decrypted Output]")
    print(decrypted_text)

    print("\nChecking correctness...")
    verify_files()

