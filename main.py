# ==========================================
# BlueFalcon Windows NetAdapter - OS Entry
# Version: 9.6
# Developer: BlueFalcon
# ==========================================

import sys
import ctypes
import customtkinter as ctk
from core import is_admin
from gui import BlueAdapterApp

if __name__ == "__main__":
    # 1. Inject Taskbar AppUserModelID to force Windows out of "python.exe" default grouping
    try:
        myappid = 'bluefalcon.networkadapter.v9.5'
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)
    except:
        pass

    # 2. Kernel Check: Request User Account Control elevation if launched as Standard User
    if not is_admin():
        print("Requesting Administrator privileges...")
        ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, " ".join(sys.argv), None, 1)
        sys.exit()

    # 3. Instantiate UI
    root = ctk.CTk()
    app = BlueAdapterApp(root)
    root.mainloop()
