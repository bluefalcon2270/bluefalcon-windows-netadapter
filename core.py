# ==========================================
# BlueFalcon Windows NetAdapter - Core Backend
# Version: 9.7
# Developer: BlueFalcon
# ==========================================

import subprocess
import json
import os
import ctypes
import sys

DATA_FILE = "blueadapter_data.json"

def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

def resource_path(relative_path):
    """ Get absolute path to resource, works for dev and for PyInstaller """
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

class AdapterCore:
    def __init__(self):
        self.profiles = {}
        self.settings = {"columns": 2}
        self.load_data()

    def load_data(self, filepath=DATA_FILE):
        if os.path.exists(filepath):
            try:
                with open(filepath, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    self.profiles = data.get("profiles", {})
                    self.settings = data.get("settings", {"columns": 2})
                    return True
            except:
                pass
        self.profiles = {}
        self.settings = {"columns": 2}
        return False

    def save_data(self):
        data = {"profiles": self.profiles, "settings": self.settings}
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)

    def get_network_adapters(self):
        cmd = 'Get-NetAdapter | Select-Object Name, InterfaceDescription, Status | ConvertTo-Json'
        try:
            result = subprocess.run(["powershell", "-Command", cmd], capture_output=True, text=True, creationflags=subprocess.CREATE_NO_WINDOW)
            if not result.stdout.strip(): return []
            
            data = json.loads(result.stdout)
            if isinstance(data, dict): data = [data]
            data.sort(key=lambda x: x.get('Name', '').lower())
            return data
        except Exception:
            return []

    def set_adapter_status(self, name, action):
        if action == "Enable":
            cmd = f'Enable-NetAdapter -Name "{name}" -Confirm:$false'
        elif action == "Disable":
            cmd = f'Disable-NetAdapter -Name "{name}" -Confirm:$false'
        else: return
        subprocess.run(["powershell", "-Command", cmd], capture_output=True, creationflags=subprocess.CREATE_NO_WINDOW)