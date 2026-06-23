# BlueFalcon Network Adapter

A modern, streamlined Windows utility to manage network adapters via custom profiles. Developed by **BlueFalcon**.

## Overview
BlueFalcon Network Adapter allows you to quickly toggle network interfaces on your Windows machine. Create dedicated profiles for different environments (e.g., Gaming, Work, Offline) and apply them with a single click.

### Core Features
* **Profile Management:** Save specific states (Enable/Disable/Ignore) for all your adapters.
* **Mini Mode:** A compact, always-on-top widget for rapid profile switching without cluttering your screen.
* **Admin Automation:** Automatically detects and requests the Windows Administrator privileges required for network management.
* **Backup & Restore:** Export and import your profiles as JSON files for safekeeping or sharing.

---

## 🛠️ Installation (Source Code)

To run the application directly via Python on your Windows machine:

1. **Download the Repository**
   Click the green **Code** button and select **Download ZIP**, then extract the folder. Alternatively, clone the repository via Git:
   ```cmd
   git clone [https://github.com/bluefalcon2270/bluefalcon-network-adapter.git](https://github.com/bluefalcon2270/bluefalcon-network-adapter.git)
   cd bluefalcon-network-adapter
   ```

2. **Install Dependencies**
   Ensure you have Python installed on your system. Install the required `customtkinter` library:
   ```cmd
   pip install customtkinter
   ```
   *(If a `requirements.txt` is added later, use: `pip install -r requirements.txt`)*

3. **Run the Application**
   Execute the script from your command prompt. The application will prompt for Administrator privileges upon launch.
   ```cmd
   python main.py
   ```

---

## 🚀 Installation (Standalone Executable)

If you prefer not to install Python and just want to run the app:

1. Navigate to the **[Releases](../../releases)** page of this repository.
2. Download the latest `BlueFalcon_Network_Adapter.exe`.
3. Double-click the downloaded `.exe` to run. Windows User Account Control (UAC) will ask for permission to apply network changes.