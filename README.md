<div align="center">

# 🔐 PyPassword Generator

<img src="https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python Version"/>
<img src="https://img.shields.io/badge/License-MIT-22c55e?style=for-the-badge" alt="License"/>
<img src="https://img.shields.io/badge/Version-0.1.0-f59e0b?style=for-the-badge" alt="Version"/>
<img src="https://img.shields.io/badge/Platform-CLI-6366f1?style=for-the-badge" alt="Platform"/>

**A simple yet powerful command-line password generator built with Python.**  
Craft strong, randomized passwords with full control over letters, symbols, and numbers.

</div>

---

## ✨ Features

- 🔡 **Custom letter count** — choose how many alphabetic characters to include
- 🔣 **Custom symbol count** — add special characters for extra security (`!`, `#`, `$`, `%`, `&`, etc.)
- 🔢 **Custom number count** — mix in digits to strengthen your password
- 🔀 **Random shuffle** — characters are randomly shuffled every time, ensuring true randomness
- ⚡ **Zero dependencies** — uses only Python's built-in `random` module

---

## 🚀 Getting Started

### Prerequisites

- Python **3.11** or higher

### Installation

```bash
# Clone the repository
git clone https://github.com/your-username/password-generator.git

# Navigate into the project directory
cd password-generator
```

### Run the Program

```bash
python password-generator.py
```

---

## 🖥️ Usage

Once you run the script, you'll be prompted to answer three simple questions:

```
Welcome to the PyPassword Generator!
How many letters would you like in your password?
> 6
How many symbols would you like?
> 2
How many numbers would you like?
> 2
```

The program will then generate a shuffled password and display it:

```
Generated password list before shuffle is: ['g', 'r', 'a', 'k', 'p', 'x', '$', '!', '4', '7']
Generated password list after shuffle is: ['4', '$', 'p', 'r', '!', 'k', '7', 'g', 'a', 'x']
Your password is: 4$pr!k7gax
```

---

## 📊 Character Sets

| Type    | Characters Available                          | Example  |
|---------|-----------------------------------------------|----------|
| 🔡 Letters | `a–z` (lowercase)                          | `g, r, x`|
| 🔣 Symbols | `! # $ % & ( ) * +`                        | `$, !`   |
| 🔢 Numbers | `0–9`                                      | `4, 7`   |

---

## 📁 Project Structure

```
password-generator/
├── password-generator.py   # Main script
├── pyproject.toml          # Project metadata
└── README.md               # Project documentation
```

---

## 🛡️ Security Tips

> [!TIP]
> For a strong password, use a **minimum of 8–12 characters** total, combining **at least 2 symbols and 2 numbers** with a mix of letters.

> [!NOTE]
> This generator uses Python's `random` module which is suitable for general use. For cryptographic purposes, consider upgrading to `secrets` module.

---

## 🤝 Contributing

Contributions are welcome! Feel free to open an issue or submit a pull request.

1. Fork the repository
2. Create your feature branch: `git checkout -b feature/amazing-feature`
3. Commit your changes: `git commit -m 'Add amazing feature'`
4. Push to the branch: `git push origin feature/amazing-feature`
5. Open a Pull Request

---

## 📄 License

This project is licensed under the **MIT License** — feel free to use, modify, and distribute it.

---

<div align="center">

Made with ❤️ and Python 🐍

</div>

