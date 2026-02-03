# Python Keylogger (Educational Demonstration)

⚠️ **This project is built strictly for educational and ethical learning purposes.**

It demonstrates how keyboard and mouse input can be:

- Captured (event listening)
- Logged to a file
- Programmatically controlled

> Unauthorized monitoring of devices or users is illegal and unethical.

---

## 📌 Project Overview

This repository demonstrates three core system-level concepts using Python and the `pynput` library:

1. Keyboard Event Listening  
2. Mouse Movement Tracking  
3. Input Automation (Controller)

---

## 📂 Project Structure
```
Python-Keylogger/
│
├── main.py            # Keyboard listener
├── Mouselistener.py   # Mouse movement listener
├── control.py         # Mouse/Keyboard controller demo
├── requirements.txt
└── README.md
```

---

## 🖥 1️⃣ Keyboard Listener

**File:** `main.py`

### Logs:
- Letters
- Numbers
- Symbols
- Space (converted properly)
- Enter (new line)
- Ignores modifier keys (Shift, Ctrl, Alt)

**Output file:** `log.txt`


### Run:

```python
python main.py
```

---

## 🖱 2️⃣ Mouse Movement Listener

**File:** `Mouselistener.py`

### Logs:

  •  Mouse X position

  •  Mouse Y position

**Example Output:**
```bash
Mouse position: (600, 300)
```
### Run:
```python
python listenMouse.py
```
## 🎮 3️⃣ Input Controller

**File:** `control.py`

### Demonstrates:

  •  Moving mouse to a specific screen coordinate

  •  Typing text programmatically

**Example:**
```python
mouse.position = (600,300)
keyboard.type("i am a key stroker")
```
### Run:
```python
python control.py
```
## 🛠 Installation

### 📌 Prerequisites

- Python 3.9 or higher
- pip
- Git

Check Python version:

```bash
python --version
```

---

# 🪟 Windows Installation

### 1️⃣ Install Python

Download from:
https://www.python.org/downloads/windows/

Make sure to check:
✔ Add Python to PATH

---

### 2️⃣ Clone Repository

```bash
git clone https://github.com/SitaramChennu/Python-Keylogger.git
cd Python-Keylogger
```

---

### 3️⃣ Create Virtual Environment (Recommended)

```bash
python -m venv venv
venv\Scripts\activate
```

---

### 4️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 5️⃣ Run the Scripts

Keyboard Listener:

```bash
python main.py
```

Mouse Listener:

```bash
python Mouselistener.py
```

Controller:

```bash
python control.py
```

---

# 🐧 Linux Installation

### 1️⃣ Install Python & Git

```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv git -y
```
---

### 2️⃣ Clone Repository

```bash
git clone https://github.com/SitaramChennu/Python-Keylogger.git
cd Python-Keylogger
```
---

### 3️⃣ Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```
---

### 4️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```
If Xlib error occurs:

```bash
sudo apt install python3-xlib
```
---

### 5️⃣ Run Scripts

```bash 
python3 main.py
```
---

## 🛑 Stop Program

Press:

```
CTRL + C
```
## 🧠 Concepts Demonstrated

### 1️⃣ Event-Driven Programming
The application listens for keyboard and mouse events and executes functions when those events occur.  
This demonstrates real-time event handling in Python.

### 2️⃣ OS-Level Input Hooks
The `pynput` library interacts with operating system APIs to monitor input devices such as the keyboard and mouse.

### 3️⃣ Input Automation
The project also demonstrates how user input can be simulated programmatically using controller classes.

---

## 🔒 Cybersecurity Perspective

Input monitoring and automation techniques are used in:

- Automation tools  
- Accessibility software  
- Testing frameworks  
- Robotic Process Automation (RPA)  
- Security research  
- Malware (if misused)

Understanding these mechanisms is important for:

- Defensive cybersecurity
- Malware analysis
- Behavioral detection systems
- Endpoint monitoring solutions

> ⚠️ This project is intended strictly for educational purposes.  
> Do not use it to monitor systems without explicit authorization.
