# 🔍 Log Analyzer - Python Log Analysis Automation

[![Python 3.14+](https://img.shields.io/badge/python-3.14+-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A Python tool designed to automate the scanning and identification of system errors, failures, and unauthorized access attempts in log files (`.log`).

Built with a focus on **Cybersecurity** and **SysAdmin** operations, the script inspects text files for critical keywords in a case-insensitive manner while featuring robust error handling.

---

## 🚀 Key Features

* **Incident Filtering:** Automatically captures events containing `ERROR`, `FAILED`, `EXCEPTION`, and custom keywords.
* **Case-Insensitive Matching:** Standardizes file contents using `.lower()` to prevent missed logs due to casing variations.
* **Robust Exception Handling (`try/except`):** Gracefully handles missing files (`FileNotFoundError`) or restricted system permissions.
* **Clean Code Standards:** Structured using standard execution guards (`if __name__ == "__main__"`).

---

## 🛠️ Built With

* **Language:** Python
* **IDE:** Visual Studio Code
* **Modules:** Built-in Python standard library (`os`)

---

## 📋 Getting Started

### Prerequisites
* Python 3 installed on your system.

### Installation & Usage

1. **Clone this repository:**
   ```bash
   git clone [https://github.com/YOUR-USERNAME/log-analyzer.git](https://github.com/YOUR-USERNAME/log-analyzer.git)
   cd log-analyzer
Ensure you have a sample log file (servidor.log) in the project directory:

Plaintext
2026-07-23 10:00:01 INFO User admin logged in successfully.
2026-07-23 10:05:12 WARNING High memory usage detected.
2026-07-23 10:12:45 ERROR Database connection failed.
2026-07-23 10:15:30 FAILED login attempt for user root from 192.168.1.50
Run the script:

Bash
python Log_analyzer.py
