# 🔐 Password Complexity Checker

A lightweight Python command-line tool that evaluates password strength based on five fundamental password-complexity criteria and provides clear suggestions for improvement.

> ⚠️ **Educational Security Project:** This project is designed for cybersecurity learning and demonstrates basic password-strength validation. It is not a replacement for a production-grade password security system.

---

## ✨ Features

The checker evaluates whether a password satisfies the following five criteria:

1. 🔤 At least **8 characters**
2. 🔠 At least one **uppercase letter** (`A–Z`)
3. 🔡 At least one **lowercase letter** (`a–z`)
4. 🔢 At least one **digit** (`0–9`)
5. 🔣 At least one **special character** (a character outside letters and digits)

The program provides:

* Overall password-strength classification
* List of missing requirements
* Interactive command-line interface
* Reusable Python function
* No external dependencies

---

## 🛠️ Tech Stack

* **Language:** Python 3.6+
* **Interface:** Command Line Interface (CLI)
* **Dependencies:** None
* **Concepts:** String manipulation, conditional logic, password validation

---

## 📋 Requirements

Before running the project, make sure you have:

* Python **3.6 or later**
* No additional Python packages are required

Check your Python version:

```bash
python --version
```

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/jeevicyber28/SCT_CS_03.git
cd SCT_CS_03
```

### 2. Run the Checker

```bash
python password_checker.py
```

---

## 💻 Usage

Enter a password when prompted:

```text
Enter your password: Example@123

Password Strength: Strong password!
```

### Weak Password Example

```text
Enter your password: pass

Password Strength: Weak password.

Suggestions:
- Password should be at least 8 characters long.
- Add at least one uppercase letter.
- Add at least one number.
- Add at least one special character.
```

---

## 🧩 Use as a Python Function

The password checker can also be imported and used in another Python program:

```python
from password_checker import check_password_strength

result, suggestions = check_password_strength("Example@123")

print(result)

for suggestion in suggestions:
    print(suggestion)
```

The function returns a tuple containing:

* **Result string**

  * `Strong password!`
  * `Moderate password.`
  * `Weak password.`

* **Suggestions list** containing the requirements that were not satisfied.

---

## 📊 Strength Classification

| Criteria Met | Classification        |
| ------------ | --------------------- |
| 5 of 5       | 🟢 Strong password!   |
| 3–4 of 5     | 🟡 Moderate password. |
| 0–2 of 5     | 🔴 Weak password.     |

---

## 📁 Project Structure

```text
SCT_CS_03/
├── password_checker.py    # Password validation and interactive CLI
└── README.md              # Project documentation
```

---

## ⚙️ How It Works

The program checks the password against five conditions:

```text
Password
   │
   ├── Length ≥ 8?
   ├── Uppercase letter?
   ├── Lowercase letter?
   ├── Digit?
   └── Special character?
          │
          ▼
   Count Criteria Met
          │
          ▼
   Classify Password
          │
          ├── 5/5 → Strong
          ├── 3–4/5 → Moderate
          └── 0–2/5 → Weak
```

If any requirement is missing, the program generates a corresponding suggestion.

---

## 🔒 Security Considerations

This project is an **introductory password-complexity checker**, not a complete password-security solution.

It does **not** evaluate:

* Password length beyond the 8-character minimum
* Estimated password entropy
* Common or breached passwords
* Dictionary words
* Repeated patterns
* Contextual information such as usernames
* Password reuse

The program does not store, transmit, or hash passwords.

> ⚠️ Avoid entering real passwords into scripts or tools that you do not fully trust.

For production authentication systems, use a well-reviewed password policy and securely hash passwords using modern password-hashing algorithms such as **Argon2id, scrypt, or bcrypt**.

---

## 🧪 Testing Checklist

Test the program with different password types:

* [ ] Very short password
* [ ] Lowercase-only password
* [ ] Uppercase + lowercase password
* [ ] Password containing numbers
* [ ] Password containing special characters
* [ ] Password satisfying all five criteria
* [ ] Password containing spaces or unusual characters
* [ ] Very long password

Example test cases:

| Password       | Expected Result |
| -------------- | --------------- |
| `pass`         | Weak            |
| `Password`     | Moderate        |
| `Password123`  | Moderate        |
| `Password@123` | Strong          |
| `Example@123`  | Strong          |

---

## 🎯 Learning Objectives

This project helps demonstrate:

* Python string handling
* Conditional statements
* Character classification
* Input validation
* Function design
* CLI-based application development
* Basic cybersecurity concepts
* Password-security fundamentals

---

## 🚧 Limitations

This tool uses a simple **rule-based scoring system**.

A password classified as **Strong** by this checker is not necessarily resistant to modern password-cracking techniques.

For example, a predictable password may satisfy all five criteria while still being relatively easy to guess.

---

## 🔮 Future Improvements

Possible enhancements include:

* Password entropy estimation
* Common-password detection
* Dictionary-word detection
* Breached-password checking
* Pattern and repetition detection
* Configurable password policies
* Password-generation functionality
* Graphical user interface
* Unit testing with `pytest`

---

## 📜 License

No license file is currently included in the repository.

Add an appropriate license before redistributing the project or accepting external contributions.

---

## 👨‍💻 Author

**Jeevi Cyber**

Cybersecurity Student | Aspiring SOC L1 Analyst

---

## ⚠️ Ethical & Legal Notice

This project is created for **educational and cybersecurity learning purposes**.

Use password-security tools responsibly and only with passwords, systems, and environments that you are authorized to test.

---

## ⭐ Final Note

This project demonstrates the fundamentals of password-complexity validation using Python and provides a simple foundation for learning more advanced password-security concepts.

**Learn • Build • Secure 🔐**
