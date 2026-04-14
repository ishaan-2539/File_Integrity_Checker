# 🔐 File Integrity Monitor (FIM)

A Python-based cybersecurity tool that detects unauthorized file changes by leveraging cryptographic hashing (SHA-256). Designed to simulate real-world **Host-based Intrusion Detection Systems (HIDS)** used in SOC environments.

---

## 🚀 Overview

This project monitors files within a directory and detects:

* 🛠️ **Modified files** (hash mismatch)
* ❌ **Deleted files**
* ➕ **Newly created files**

It works by generating a baseline snapshot of file hashes and comparing it against subsequent scans to identify potential tampering.

---

## 🧠 How It Works

1. Recursively scans directories using `os.walk()`
2. Computes **SHA-256 hashes** for each file
3. Stores baseline hashes in a `hashes.json` file
4. On re-scan:

   * Compares current hashes with baseline
   * Flags any integrity violations

---

## ⚙️ Features

* 🔍 Recursive directory scanning
* 🔐 SHA-256 cryptographic hashing
* 📦 Chunk-based file reading (efficient for large files)
* 💾 JSON-based baseline storage
* 🚨 Detection of modified, deleted, and new files
* 🧩 Modular and extensible design

---

## 🛠️ Tech Stack

* **Python**
* `hashlib` (hashing)
* `os` (directory traversal)
* `json` (data persistence)

---

## ▶️ Installation & Usage

```bash
git clone https://github.com/ishaan-2539/File_Integrity_Checker.git
cd File_Integrity_Checker
python main.py
```

---

## 🧪 Example Output

```
[MODIFIED] /test/config.txt
[DELETED] /test/logs.txt
[NEW FILE] /test/script.py
```

---

## 📸 Demo

*Add a screenshot of your terminal output here*

```
<img width="337" height="144" alt="image" src="https://github.com/user-attachments/assets/8631e8ca-b062-43a3-a308-7bfc57da03db" />


```

---

## 🎯 Real-World Relevance

This project replicates core concepts used in:

* Host-based Intrusion Detection Systems (HIDS)
* File Integrity Monitoring (FIM)
* Security Operations Center (SOC) workflows

Use cases include:

* Detecting unauthorized system changes
* Monitoring critical directories (e.g., `/etc`, config files)
* Supporting compliance requirements (e.g., PCI-DSS)

---

## 🔮 Future Improvements

* ⏱️ Real-time monitoring using `watchdog`
* 📜 Logging system with timestamps
* 🖥️ CLI interface using `argparse`
* 🔐 HMAC-based tamper protection

---

## 👤 Author

**Ishaan Nautiyal**
Aspiring Cybersecurity Analyst

* GitHub: https://github.com/ishaan-2539
* LinkedIn: https://linkedin.com/in/ishaan-nautiyal

---

## 📜 License

This project is licensed under the MIT License.
