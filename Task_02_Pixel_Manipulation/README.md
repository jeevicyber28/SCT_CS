# 🖼️ Image Encryption and Decryption with Python

### Educational Image Security Project

A simple Python-based educational project that demonstrates **image encryption and decryption** by applying a numeric shift to the RGB color channels of an image using **Pillow**.

The same numeric key can be used to reverse the transformation and reconstruct the original image.

> ⚠️ **Security Note**
>
> This project is designed for **learning and cybersecurity demonstrations only**. It is **not a secure modern encryption system** and should not be used to protect sensitive or confidential images.

---

## 📌 Overview

This project demonstrates how image pixels can be transformed programmatically by modifying their color-channel values.

During encryption, a numeric key is added to the:

* 🔴 Red channel
* 🟢 Green channel
* 🔵 Blue channel

During decryption, the same key is subtracted from each channel.

The project also supports **RGBA images**, where the alpha/transparency channel is preserved unchanged.

---

## ✨ Features

* 🖼️ Encrypt RGB images
* 🖼️ Encrypt RGBA images
* 🔓 Decrypt encrypted images
* 🔑 Use the same numeric key for encryption and decryption
* 🎨 Modify RGB color channels
* 👻 Preserve alpha transparency in RGBA images
* 🔄 Wrap channel values using modulo arithmetic
* 💻 Interactive command-line interface
* 📂 Support relative and absolute image paths
* ➕ Support positive keys
* ➖ Support negative keys
* 🔢 Support keys larger than 255

---

## 🛠️ Technology Stack

| Technology            | Purpose                    |
| --------------------- | -------------------------- |
| **Python 3.6+**       | Main programming language  |
| **Pillow**            | Image processing           |
| **RGB/RGBA**          | Image color representation |
| **Modulo Arithmetic** | Pixel-value wrapping       |
| **CLI**               | Interactive interface      |

---

## 📁 Project Structure

```text id="q7x9ab"
SCT_CS_02/
│
├── main.py          # Image encryption/decryption program
├── encrypted.png    # Example encrypted image
├── decrypted.png    # Example decrypted image
└── README.md        # Project documentation
```

---

# ⚙️ Requirements

Before running the project, make sure you have:

* Python **3.6 or later**
* `pip`
* Pillow
* Terminal / Command Prompt

---

# 📦 Installation

## 1. Clone the Repository

```bash id="w8n2xk"
git clone https://github.com/jeevicyber28/SCT_CS_02.git
cd SCT_CS_02
```

## 2. Install Pillow

Install the required dependency using:

```bash id="8v4z3m"
python -m pip install Pillow
```

You can also install from a requirements file if one is added to the project later:

```bash id="f4w8k2"
python -m pip install -r requirements.txt
```

---

# ▶️ Usage

Run the program using:

```bash id="m6t1qa"
python main.py
```

The program provides two options:

```text id="q1d4xf"
1. Encrypt
2. Decrypt
```

---

# 🔐 Image Encryption

Select option `1` to encrypt an image.

Example:

```text id="1h7x8n"
1. Encrypt
2. Decrypt

Enter choice: 1
Enter image path: input.png
Enter key (number): 50
```

The encrypted image is saved as:

```text id="0frqg5"
encrypted.png
```

---

# 🔓 Image Decryption

To decrypt the image, run the program again and select option `2`.

Use the **same key** that was used during encryption.

```text id="n8v3qs"
1. Encrypt
2. Decrypt

Enter choice: 2
Enter image path: encrypted.png
Enter key (number): 50
```

The decrypted image is saved as:

```text id="2a5r7c"
decrypted.png
```

---

# 🧠 How It Works

The program processes the image pixel by pixel.

Each RGB pixel contains three primary color-channel values:

```text id="5kw9bh"
Red
Green
Blue
```

Each channel normally has a value between:

```text id="q6kz8v"
0 - 255
```

---

## 🔐 Encryption Formula

During encryption, the key is added to each RGB channel:

```text id="c9s7nm"
red'   = (red   + key) % 256
green' = (green + key) % 256
blue'  = (blue  + key) % 256
```

For example, if:

```text id="x2p5qa"
Red   = 100
Green = 150
Blue  = 200
Key   = 50
```

The encrypted pixel becomes:

```text id="3n8vkl"
Red   = 150
Green = 200
Blue  = 250
```

---

# 🔓 Decryption Formula

During decryption, the same key is subtracted:

```text id="j5k3rp"
red'   = (red   - key) % 256
green' = (green - key) % 256
blue'  = (blue  - key) % 256
```

Using the same key restores the original channel values.

---

# 🔄 Modulo Operation

Pixel values must remain between `0` and `255`.

The modulo operation ensures that values wrap around when they exceed the valid range.

For example:

```text id="p9w2mv"
250 + 50 = 300

300 % 256 = 44
```

Therefore:

```text id="z3c7kn"
250 + 50 → 44
```

Similarly:

```text id="r6x1qb"
20 - 50 = -30

(-30) % 256 = 226
```

This allows the program to safely handle values outside the normal RGB range.

---

# 👻 RGBA Image Support

RGBA images contain four channels:

```text id="j7f4mc"
R → Red
G → Green
B → Blue
A → Alpha
```

The project modifies only:

```text id="5v9x2a"
R
G
B
```

The alpha channel remains unchanged.

This allows transparent images to retain their transparency information.

---

# 🔑 Key Behavior

The program accepts integer keys of different sizes.

### Key = 0

A key of `0` leaves the image unchanged:

```text id="9w2p6j"
(red + 0) % 256 = red
```

### Key > 256

Large keys are automatically reduced through modulo arithmetic.

For example:

```text id="r5c1fz"
300 % 256 = 44
```

Therefore, a key of `300` behaves like a key of `44`.

### Negative Keys

Negative integer keys are also supported because the channel calculation uses modulo arithmetic.

---

# 🖥️ Example Workflow

```text id="h6r3mq"
             Input Image
                  │
                  ▼
            Read Image
                  │
                  ▼
          Read Pixel Values
                  │
                  ▼
       Add Numeric Key to RGB
                  │
                  ▼
          Modulo 256
                  │
                  ▼
         Encrypted Image
                  │
                  │
             Same Key
                  │
                  ▼
        Subtract Numeric Key
                  │
                  ▼
          Modulo 256
                  │
                  ▼
          Decrypted Image
```

---

# 🧪 Example

Suppose an image pixel contains:

```text id="3q9n7b"
RGB = (100, 150, 200)
```

Using a key of:

```text id="9z2k4m"
50
```

Encryption produces:

```text id="t5c8qx"
RGB = (150, 200, 250)
```

Decryption:

```text id="k4r6wp"
RGB = (150 - 50,
       200 - 50,
       250 - 50)
```

Result:

```text id="v2m9sa"
RGB = (100, 150, 200)
```

Thus, the original pixel values are reconstructed.

---

# 📂 Output Files

The program generates two output files in the current working directory:

```text id="7k5n2x"
encrypted.png
decrypted.png
```

### `encrypted.png`

Contains the transformed image after applying the numeric key.

### `decrypted.png`

Contains the image after reversing the transformation.

> ⚠️ Existing files with these names may be overwritten.

---

# ⚠️ Important Notes

* Use the **same key** for encryption and decryption.
* The input image path can be relative or absolute.
* The program expects a valid image file.
* The key must be an integer.
* A key of `0` leaves the image unchanged.
* Negative keys are accepted.
* Large keys are supported.
* Output files are created in the current working directory.
* Existing `encrypted.png` and `decrypted.png` files may be overwritten.
* Supported image formats depend on the installed Pillow build.
* PNG and common formats such as JPEG are typically supported.

---

# 🔐 Security Considerations

This project demonstrates **pixel transformation**, not modern cryptographic security.

The method directly modifies image color values using a reversible numeric shift.

It does **not** provide:

* ❌ Strong encryption
* ❌ Authentication
* ❌ Integrity protection
* ❌ Secure key management
* ❌ Cryptographic randomness
* ❌ Modern confidentiality guarantees

Therefore, this implementation should **not** be used to protect sensitive images.

For real-world image protection, modern authenticated encryption algorithms should be used instead.

---

# 🎓 Learning Objectives

This project helps demonstrate:

* 🖼️ Image processing with Python
* 🔐 Basic encryption concepts
* 🔓 Reversible transformations
* 🎨 RGB and RGBA color channels
* 🧮 Modulo arithmetic
* 🔢 Numeric key handling
* 📂 File input/output
* 🐍 Python programming
* 🛡️ Basic cybersecurity concepts

---

# ⚠️ Limitations

The current implementation has several limitations:

* Uses a simple numeric transformation
* Does not provide modern cryptographic security
* Does not encrypt image metadata
* Does not authenticate the encrypted image
* Does not provide secure key management
* Output filenames are fixed
* Existing output files may be overwritten
* Invalid input may result in Python or Pillow errors
* The transformation is reversible when the key is known

---

# 💡 Possible Future Improvements

For further educational development, the project could include:

* ✅ Input validation
* ✅ Better error handling
* ✅ Configurable output filenames
* ✅ Automatic format detection
* ✅ Progress indicators for large images
* ✅ GUI interface
* ✅ Unit tests
* ✅ Image comparison before and after transformation
* ✅ Educational visualization of RGB channels
* ✅ Demonstration of why simple pixel shifting is not secure
* ✅ Comparison with modern authenticated encryption

---

# 🧪 Testing Checklist

Before considering the project complete, verify:

* [ ] Python is installed
* [ ] Pillow is installed
* [ ] Repository clones successfully
* [ ] Program starts correctly
* [ ] Valid image can be loaded
* [ ] RGB images can be processed
* [ ] RGBA images can be processed
* [ ] Alpha channel remains unchanged
* [ ] Positive keys work
* [ ] Negative keys work
* [ ] Large keys work
* [ ] Key `0` leaves the image unchanged
* [ ] Encryption creates `encrypted.png`
* [ ] Decryption creates `decrypted.png`
* [ ] Decryption with the same key reconstructs the original pixel values

---

# 🐛 Troubleshooting

### `ModuleNotFoundError: No module named 'PIL'`

Install Pillow:

```bash id="6w4p3z"
python -m pip install Pillow
```

---

### Image cannot be opened

Verify that:

* The image path is correct.
* The file exists.
* The format is supported by Pillow.

Try using an absolute path if necessary.

---

### Decrypted image is not the expected result

Make sure you are using the **same key** that was used during encryption.

For example:

```text id="4s7m2x"
Encryption key: 50
Decryption key: 50
```

---

### Output file already exists

The program writes to:

```text id="5x8v2q"
encrypted.png
decrypted.png
```

Existing files with those names may be overwritten.

Back up important files before running the program.

---

# 🤝 Contributing

Contributions are welcome when they improve:

* Documentation
* Code quality
* Testing
* Error handling
* Educational explanations
* Accessibility

### Contribution Steps

```text id="9p4x6m"
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test the project
5. Update the documentation
6. Create a pull request
```

Please keep improvements focused on **educational and responsible cybersecurity use**.

---

# 📜 License

No license file is currently included in the repository.

Add an appropriate license before redistributing the project or accepting external contributions.

---

# 👨‍💻 Author

Created by **jeevicyber28** as part of a cybersecurity learning project.

### Repository

`SCT_CS_02`

---

# 🙏 Acknowledgements

* **Python** — Programming language
* **Pillow** — Image processing library
* **Cybersecurity learning community** — Educational security experimentation

---

# ⭐ Final Note

This project is designed to demonstrate how image pixels and color channels can be transformed using simple mathematical operations.

It is an excellent way to learn about:

**Python + Image Processing + Encryption Concepts + RGB Channels + Modulo Arithmetic**

> 🔐 **Use this project to understand encryption concepts — not to protect sensitive images.**
