# 🔐 Caesar Cipher

### Classic Substitution Cipher in Python

A simple Python implementation of the **Caesar Cipher**, a classic substitution cipher that encrypts and decrypts text by shifting alphabetic characters by a configurable number of positions.

> ⚠️ **Security Note**
>
> The Caesar Cipher is intended for **educational purposes and demonstrations only**. Because it has a very small key space and is easily broken by brute force, it should **not** be used to protect passwords, credentials, or sensitive information.

---

## 📌 Overview

The **Caesar Cipher** is one of the simplest and most well-known encryption techniques.

Each alphabetic character is shifted by a fixed number of positions in the alphabet.

For example, with a shift of **3**:

```text
A → D
B → E
C → F
...
X → A
Y → B
Z → C
```

The same shift can be reversed to decrypt the message.

This project provides both:

* 🔒 Encryption
* 🔓 Decryption
* 💻 Interactive command-line usage
* 🐍 Python module usage

---

## ✨ Features

* 🔒 Encrypt text using a configurable shift
* 🔓 Decrypt previously encrypted text
* ➕ Support positive shifts
* ➖ Support negative shifts
* 🔤 Preserve uppercase letters
* 🔡 Preserve lowercase letters
* 🔢 Keep numbers unchanged
* ✨ Keep spaces and punctuation unchanged
* 🔄 Support shifts larger than 26
* 🧮 Use modulo arithmetic for alphabet wrapping
* 💻 Interactive command-line interface
* 🐍 Use encryption/decryption functions from another Python program
* 🚫 No external dependencies

---

## 🛠️ Technology Stack

| Technology            | Purpose                    |
| --------------------- | -------------------------- |
| **Python 3.6+**       | Programming language       |
| **Modulo Arithmetic** | Alphabet wrapping          |
| **CLI**               | Interactive user interface |
| **Python Functions**  | Encryption and decryption  |

---

## 📁 Project Structure

```text
SCT_CS_01/
│
├── caesar_cipher.py    # Encryption, decryption, and interactive CLI
├── LICENSE             # MIT License
└── README.md           # Project documentation
```

---

# ⚙️ Requirements

Before running the project, make sure you have:

* Python **3.6 or later**
* Terminal / Command Prompt
* No additional Python packages

This project uses only Python's standard functionality.

---

# 🚀 Getting Started

## 1. Clone the Repository

```bash
git clone https://github.com/jeevicyber28/SCT_CS_01.git
cd SCT_CS_01
```

---

# ▶️ Run the Interactive Program

Start the program using:

```bash
python caesar_cipher.py
```

The program will ask you whether you want to:

```text
e → Encrypt
d → Decrypt
```

It then requests:

1. Your message
2. The shift value

---

## 🔒 Encryption Example

```text
Caesar Cipher Program

Type 'e' to encrypt or 'd' to decrypt: e
Enter your message: Hello, World!
Enter shift value: 3

Encrypted message: Khoor, Zruog!
```

---

## 🔓 Decryption Example

To decrypt the encrypted message, select `d` and use the same shift value:

```text
Caesar Cipher Program

Type 'e' to encrypt or 'd' to decrypt: d
Enter your message: Khoor, Zruog!
Enter shift value: 3

Decrypted message: Hello, World!
```

---

# 🧠 How It Works

The Caesar Cipher works by moving each alphabetic character forward or backward through the alphabet.

For a shift of **3**:

```text
Plain:      A B C D E F ... X Y Z
            ↓ ↓ ↓ ↓ ↓ ↓     ↓ ↓ ↓
Cipher:     D E F G H I ... A B C
```

### Example

```text
Original:
Hello

Shift:
3

Encrypted:
Khoor
```

Each character is shifted individually:

```text
H → K
e → h
l → o
l → o
o → r
```

The same principle is applied to the complete message.

---

# 🔄 Alphabet Wrapping

The cipher uses modulo arithmetic to wrap around when the end of the alphabet is reached.

For example:

```text
X + 3 → A
Y + 3 → B
Z + 3 → C
```

This allows any integer shift to be used.

For example:

```text
Shift = 29
```

is equivalent to:

```text
29 % 26 = 3
```

So a shift of `29` produces the same result as a shift of `3`.

---

# 🔓 Decryption

Decryption reverses the encryption process.

If encryption uses:

```text
+3
```

decryption uses:

```text
-3
```

Example:

```text
Encrypted:
Khoor, Zruog!

Shift:
3

Decrypted:
Hello, World!
```

---

# 🐍 Use as a Python Module

The encryption and decryption functions can also be imported into another Python program.

```python
from caesar_cipher import caesar_encrypt, caesar_decrypt

message = "Attack at Dawn!"
shift = 4

encrypted = caesar_encrypt(message, shift)
decrypted = caesar_decrypt(encrypted, shift)

print(encrypted)
print(decrypted)
```

### Output

```text
Exxego ex Hear!
Attack at Dawn!
```

---

# 🧩 Functions

## `caesar_encrypt(text, shift)`

Encrypts a given string using the specified integer shift.

### Parameters

| Parameter | Type  | Description                  |
| --------- | ----- | ---------------------------- |
| `text`    | `str` | Message to encrypt           |
| `shift`   | `int` | Number of positions to shift |

### Returns

```text
str
```

The encrypted message.

---

## `caesar_decrypt(text, shift)`

Decrypts a previously encrypted message using the specified shift.

### Parameters

| Parameter | Type  | Description               |
| --------- | ----- | ------------------------- |
| `text`    | `str` | Message to decrypt        |
| `shift`   | `int` | Original encryption shift |

### Returns

```text
str
```

The decrypted message.

---

# 🧪 Examples

### Example 1 — Basic Encryption

```text
Input:
Hello

Shift:
3

Output:
Khoor
```

### Example 2 — Lowercase Preservation

```text
Input:
hello

Shift:
3

Output:
khoor
```

### Example 3 — Uppercase Preservation

```text
Input:
HELLO

Shift:
3

Output:
KHOOR
```

### Example 4 — Numbers and Symbols

```text
Input:
Hello123!

Shift:
3

Output:
Khoor123!
```

Numbers and symbols remain unchanged.

### Example 5 — Negative Shift

```text
Input:
Hello

Shift:
-3

Output:
Ebiil
```

---

# 🔐 Security Considerations

The Caesar Cipher is **not secure modern encryption**.

Its key space contains only a small number of meaningful shifts, making it easy to break through:

* Brute-force attacks
* Frequency analysis
* Known-plaintext attacks

For example, an attacker can try every possible shift and quickly identify the readable message.

Therefore, this project should be used only for:

* 🎓 Learning cryptography concepts
* 🧪 Classroom demonstrations
* 💻 Python practice
* 🔬 Understanding substitution ciphers
* 🛡️ Introductory cybersecurity exercises

Do **not** use Caesar Cipher to protect:

* Passwords
* API keys
* Personal information
* Financial information
* Authentication data
* Confidential files

---

# 💡 Learning Objectives

This project helps demonstrate:

* 🔐 Basic cryptography concepts
* 🔄 Encryption and decryption
* 🧮 Modulo arithmetic
* 🔤 ASCII/Unicode character handling
* 🐍 Python functions
* 📥 User input handling
* 💻 Command-line applications
* 🛡️ Basic cybersecurity principles

---

# ⚠️ Limitations

The Caesar Cipher has several important limitations:

* Very small key space
* Easily brute-forced
* Vulnerable to frequency analysis
* Not suitable for modern security
* Does not provide authentication
* Does not protect against message modification
* Designed only for alphabetic substitution

It should therefore be considered a **learning cipher rather than a secure encryption system**.

---

# 🔮 Possible Future Improvements

For further educational development, the project could include:

* 🔢 Automatic shift validation
* 🔄 Brute-force decryption demonstration
* 📊 Frequency-analysis visualization
* 🧪 Unit tests
* 📄 File encryption demonstration using synthetic data
* 🖥️ Graphical user interface
* 🔐 Comparison with modern cryptographic algorithms
* 📚 Interactive cryptography learning mode
* 📝 Improved error handling

> Any future security features should remain focused on education and authorized experimentation.

---

# 🧪 Testing Checklist

Before considering the project complete, verify:

* [ ] Python is installed
* [ ] Repository clones successfully
* [ ] Program starts without errors
* [ ] Encryption works correctly
* [ ] Decryption returns the original message
* [ ] Uppercase letters are preserved
* [ ] Lowercase letters are preserved
* [ ] Numbers remain unchanged
* [ ] Spaces remain unchanged
* [ ] Punctuation remains unchanged
* [ ] Positive shifts work
* [ ] Negative shifts work
* [ ] Shifts larger than 26 work
* [ ] Imported functions work correctly

---

# 🤝 Contributing

Contributions are welcome when they improve:

* Documentation
* Code quality
* Testing
* Accessibility
* Educational explanations
* Cryptography demonstrations

### Contribution Steps

```text
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test the project
5. Update documentation if necessary
6. Create a pull request
```

Please keep contributions focused on **educational and responsible cybersecurity use**.

---

# 📜 License

This project is distributed under the **MIT License**.

See the [`LICENSE`](LICENSE) file for the complete license text.

---

# 👨‍💻 Author

Created by **jeevicyber28** as part of a cybersecurity learning project.

### Repository

`SCT_CS_01`

---

# 🙏 Acknowledgements

This project was created to support learning in:

* Python programming
* Cryptography
* Cybersecurity
* Classical encryption techniques

---

# ⭐ Final Note

The Caesar Cipher is historically important and excellent for understanding the fundamentals of encryption, but it should **never be considered secure by modern standards**.

> **Learn cryptography with simple ciphers — use modern cryptography for real security.** 🔐
