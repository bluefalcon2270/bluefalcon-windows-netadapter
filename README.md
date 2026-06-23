<div align="center">

# 🦅 BlueFalcon Network Adapter

**A professional Windows desktop utility to profile, manage, and instantly toggle network interfaces.**

![Platform](https://img.shields.io/badge/Platform-Windows%2010%20%7C%2011-0078D6?style=for-the-badge&logo=windows&logoColor=white)
[![Version](https://img.shields.io/badge/Version-v9.3-007AFF?style=for-the-badge)](https://github.com/bluefalcon2270/bluefalcon-network-adapter/releases)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)
[![YouTube](https://img.shields.io/badge/YouTube-FF0000?style=for-the-badge&logo=youtube&logoColor=white)](https://www.youtube.com/@BlueFalcon2270)

<br />
</div>

A modern, multi-threaded desktop application designed to take the friction out of managing Windows network hardware. Operate in **Staging Mode** to craft multi-adapter profile batches, or flip on **Live Mode** to use the dashboard as an instant hardware light-switch.

![Dashboard Preview](<Screenshot_Placeholder.png>)

## 🚀 How to Use

**Step 1: Download**
* Navigate to the **Releases** section on the right side of this repository.
* Download the compiled `BlueFalcon_Network_Adapter_v9.3.exe`. No installation is required.

**Step 2: First Launch**
* Place the `.exe` inside a dedicated folder anywhere on your computer.
* Double-click to run. Windows User Account Control (UAC) will automatically request **Administrator privileges** *(strictly required by the Windows OS Kernel to manipulate physical network controllers)*.

**Step 3: Choose your Workflow**
* **Batch Profiles (Default):** Leave *Live Apply* OFF. Set your switches to `Enable`/`Ignore`/`Disable`, hit **`➕`** to save the setup as a profile, and click **Apply Profile** to trigger them all at once.
* **Live Mode:** Toggle **`⚡ Live Apply`** to ON. The master apply button will lock out; clicking any adapter's segmented switch will now instantly alter that hardware's live Windows routing on the fly.

<br>

## 🌟 Architecture & Features

Built on a modular **Model-View-Controller** design pattern to separate the Win32 API logic from the CustomTkinter rendering engine:

* `main.py`: Entry point launcher, UAC elevation check, and Taskbar AppUserModelID injection.
* `core.py`: PowerShell sub-process routing, JSON state persistence, and OS hardware polling.
* `gui.py`: Optimistic UI rendering, grid math, Tabview modals, and thread-safe Toast triggers.

<br>

## 💻 For Developers

Ensure you are running **Python 3.10+** on Windows.

1. **Clone the repository:**
```cmd
   git clone [https://github.com/bluefalcon2270/bluefalcon-network-adapter.git](https://github.com/bluefalcon2270/bluefalcon-network-adapter.git)
   cd bluefalcon-network-adapter
   ```

2. **Install dependencies:**
```cmd
   pip install -r requirements.txt
   ```

3. **Launch Suite:**
```cmd
   python main.py
   ```

### PyInstaller Compilation (.exe)

When packing a multi-file Python project, point PyInstaller **strictly at the entry point**. It will analyze the AST and swallow `core.py` and `gui.py` automatically:

```cmd
pyinstaller --noconsole --onefile --icon="icon.ico" --add-data "icon.ico;." --name "BlueFalcon_Network_Adapter_v9.3" "main.py"
```

<br>

## ✅ Supported Systems

* **Windows 11:** Fully Supported (x64 / ARM64 via native OS emulation)
* **Windows 10:** Fully Supported (Requires native PowerShell 5.1+)