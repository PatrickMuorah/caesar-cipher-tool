# Caesar Cipher Encryption/Decryption Tool

A Python command-line tool implementing the classical **Caesar cipher**, a substitution cipher where each letter is shifted by a fixed number of positions in the alphabet. Built to study foundational cryptography concepts, including substitution ciphers and their vulnerabilities.

## Features

- Encrypt and decrypt text using a user-defined shift key (1–25)
- Preserves letter case and leaves non-alphabetic characters (spaces, punctuation, numbers) unchanged
- Simple interactive menu-driven interface

## How It Works

Each letter in the input is shifted forward (encryption) or backward (decryption) by the chosen key, wrapping around the alphabet as needed. For example, with a shift of 3:

```
Plaintext:  HELLO WORLD
Ciphertext: KHOOR ZRUOG
```

## Getting Started

### Requirements

- Python 3.6+

### Running the Program

```bash
python caesar_cipher.py
```

You'll see a menu:

```
Select an option:
1. Encrypt
2. Decrypt
3. Exit
```

**To encrypt:**
1. Enter `1`
2. Type the text you want to encrypt
3. Enter a shift key between 1 and 25

**To decrypt:**
1. Enter `2`
2. Type the ciphertext
3. Enter the same shift key that was used to encrypt it

**Example:**
```
Input Plaintext: HELLO WORLD
Enter shift key (1-25): 3
Output Ciphertext: KHOOR ZRUOG
```

## A Note on Security

The Caesar cipher is a **classical cipher with no real-world security value** — it has only 25 possible keys, making it trivially breakable by brute force (or even by hand, via frequency analysis). This project is a learning exercise in basic substitution cipher logic, not a tool intended for protecting real data. It's a starting point for exploring cryptography, motivating the study of stronger, modern encryption standards (e.g., AES).

## Possible Future Improvements

- Add brute-force / frequency-analysis cipher-breaking as a third mode
- Extend to a Vigenère cipher (polyalphabetic substitution) for a stronger variant
- Add file input/output support for encrypting whole documents
