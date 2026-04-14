# 🔐 File Integrity Checker

A Python-based cybersecurity tool that detects unauthorized file changes using SHA-256 hashing.

## 📌 Features

* Detects **modified**, **deleted**, and **new files**
* Uses **SHA-256 hashing** for integrity verification
* Efficient **chunk-based file reading**
* Recursive directory scanning
* JSON-based baseline storage

## 🧠 How It Works

1. Generates hash values for files in a directory
2. Stores them as a baseline (`hashes.json`)
3. On subsequent runs, compares new hashes with stored ones
4. Flags any changes

## ⚙️ Installation

```bash
git clone https://github.com/YOUR_USERNAME/file-integrity-checker.git
cd file-integrity-checker
pip install -r requirements.txt
```

## ▶️ Usage

```bash
python main.py
```

## 🧪 Example Output

```
[MODIFIED] test/file1.txt
[DELETED] test/file2.txt
[NEW FILE] test/file3.txt
```

## 🚀 Future Improvements

* Real-time monitoring using watchdog
* CLI arguments using argparse
* Logging system
* HMAC-based tamper protection

## 📚 Tech Stack

* Python
* hashlib
* os
* json

## 👤 Author

Ishaan Nautiyal

## 📜 License

MIT License
