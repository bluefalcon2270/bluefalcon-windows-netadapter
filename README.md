<div align="center">

# 🦅 BlueFalcon Network Adapter

**A professional Windows desktop utility to profile, manage, and instantly toggle network interfaces.**

![Platform](https://img.shields.io/badge/Platform-Windows%2010%20%7C%2011-0078D6?style=for-the-badge&logo=windows&logoColor=white)
[![Version](https://img.shields.io/badge/Version-v9.1-007AFF?style=for-the-badge)](https://github.com/bluefalcon2270/bluefalcon-network-adapter/releases)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)
[![YouTube](https://img.shields.io/badge/YouTube-FF0000?style=for-the-badge&logo=youtube&logoColor=white)](https://www.youtube.com/@BlueFalcon2270)

<br />
</div>

A modern, asynchronous desktop application designed to take the friction out of managing Windows network hardware. Create multi-adapter states (e.g., *Gaming Mode: Wi-Fi Off / Ethernet On / Virtual Adapter On*), store them as custom profiles, and deploy them system-wide with a single click.

![Dashboard Preview](<Screenshot_Placeholder.png>)

## 🚀 How to Use

**Step 1: Download**
* Navigate to the **Releases** section on the right side of this repository.
* Download the compiled `BlueFalcon_Network_Adapter_v9.1.exe`. No installation is required.

**Step 2: First Launch**
* Place the `.exe` inside a dedicated folder anywhere on your computer.
* Double-click to run. Windows User Account Control (UAC) will automatically request **Administrator privileges** *(strictly required by Windows OS to enable/disable physical network hardware)*.
* The app will automatically generate a `blueadapter_data.json` file inside that folder to preserve your custom layouts.

**Step 3: Create & Apply Profiles**
* Set the target state for each listed adapter using the segmented switches: **`Enable`**, **`Ignore`**, or **`Disable`**.
* Click the **`➕`** button on the top bar, give your profile a name (e.g., *"Work Office"*), and hit Save.
* Select any saved profile from the dropdown and click **Apply** to instantly alter your live Windows network routing.

<br>

## 🌟 Features

* **Zero-Friction Batching:** Toggle 5 different network adapters simultaneously without digging through the legacy Windows Control Panel.
* **Always-On-Top Mini Mode:** Collapse the UI into a tiny `300x160` floating quick-switcher to jump between profiles while inside full-screen apps or games.
* **Self-Elevating Logic:** Built-in Windows API hooks detect your user tier and safely request Admin rights automatically upon standard user launch.
* **Portable Configuration:** Export your custom profiles as a `.json` backup to put onto a USB thumb drive or sync to a secondary workstation.
* **Responsive Grid Engine:** Dynamically re-flows adapter cards from 1 to 4 columns based on your active window size and settings preference.

<br>

## 💻 For Developers

To run the source code directly or compile your own custom build, ensure you are running **Python 3.10+** on Windows.

1. **Clone the repository:**
```cmd
   git clone [https://github.com/bluefalcon2270/bluefalcon-network-adapter.git](https://github.com/bluefalcon2270/bluefalcon-network-adapter.git)
   cd bluefalcon-network-adapter
   ```

2. **Install dependencies:**
```cmd
   pip install -r requirements.txt
   ```

3. **Run directly:**
```cmd
   python main.py
   ```

### Compiling to an Executable (.exe)

To pack the script into a standalone `.exe` using PyInstaller (with the background PowerShell console suppressed):

```cmd
pyinstaller --noconsole --onefile --name "BlueFalcon Network Adapter v9.1" "main.py"
```
*(Note: If you bind a custom `.ico` file to the app later, inject `--icon="app_icon.ico"` into the command above).*

<br>

## ✅ Supported Systems

* **Windows 11:** Fully Supported (x64 / ARM64 via native emulation)
* **Windows 10:** Fully Supported (Requires native PowerShell 5.1+)