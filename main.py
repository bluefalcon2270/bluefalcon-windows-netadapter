# ==========================================
# BlueFalcon Network Adapter
# Version: 9.1
# Developer: BlueFalcon
# ==========================================

import customtkinter as ctk
import subprocess
import json
import os
import ctypes
import sys
from tkinter import filedialog

# ==========================================
# APP CONFIGURATION & THEME
# ==========================================
ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

DATA_FILE = "blueadapter_data.json"

# Modern Fonts
FONT_HEADING = ("Segoe UI", 15, "bold")
FONT_BODY = ("Segoe UI", 13)
FONT_SMALL = ("Segoe UI", 11)
FONT_APPLY = ("Segoe UI", 14, "bold")

def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

class BlueAdapterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("BlueFalcon Network Adapter v9.1")
        self.root.geometry("900x850")
        self.root.minsize(800, 700)
        
        self.profiles = {}
        self.settings = {"columns": 2}
        self.load_data()
        
        self.adapter_vars = {} 
        self.adapter_cards = [] 
        self.mini_window = None
        self._toast_timer = None

        self.build_main_ui()
        self.refresh_adapters()

    # ==========================================
    # DATA MANAGEMENT
    # ==========================================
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

    # ==========================================
    # NETWORK FUNCTIONS
    # ==========================================
    def get_network_adapters(self):
        cmd = 'Get-NetAdapter | Select-Object Name, InterfaceDescription, Status | ConvertTo-Json'
        try:
            result = subprocess.run(["powershell", "-Command", cmd], capture_output=True, text=True, creationflags=subprocess.CREATE_NO_WINDOW)
            if not result.stdout.strip(): return []
            
            data = json.loads(result.stdout)
            if isinstance(data, dict): data = [data]
            data.sort(key=lambda x: x.get('Name', '').lower())
            return data
        except Exception as e:
            self.show_toast(f"Failed to fetch adapters!", is_error=True)
            return []

    def set_adapter_status(self, name, action):
        if action == "Enable":
            cmd = f'Enable-NetAdapter -Name "{name}" -Confirm:$false'
        elif action == "Disable":
            cmd = f'Disable-NetAdapter -Name "{name}" -Confirm:$false'
        else: return
        subprocess.run(["powershell", "-Command", cmd], capture_output=True, creationflags=subprocess.CREATE_NO_WINDOW)

    # ==========================================
    # UI BUILDING
    # ==========================================
    def build_main_ui(self):
        # 1. Main Header
        header_frame = ctk.CTkFrame(self.root, fg_color="transparent")
        header_frame.pack(side="top", fill="x", padx=20, pady=(20, 0))

        # Title & Icon (Left side)
        title_frame = ctk.CTkFrame(header_frame, fg_color="transparent")
        title_frame.pack(side="left")

        icon_label = ctk.CTkLabel(title_frame, text="🌐", font=("Segoe UI", 26))
        icon_label.pack(side="left", padx=(0, 8))

        app_name_label = ctk.CTkLabel(title_frame, text="BlueFalcon Adapter", font=("Segoe UI", 22, "bold"), text_color="#007AFF")
        app_name_label.pack(side="left", padx=(0, 6))

        version_label = ctk.CTkLabel(title_frame, text="v9.1", font=("Segoe UI", 14, "bold"), text_color="#8E8E93")
        version_label.pack(side="left", pady=(6, 0)) 

        # Tool Buttons (Right side)
        btn_about = ctk.CTkButton(header_frame, text="ⓘ", command=self.open_about, fg_color="transparent", hover_color="#374151", border_width=1, border_color="#4B5563", width=40, font=FONT_HEADING)
        btn_about.pack(side="right", padx=(10, 0))
        
        btn_settings = ctk.CTkButton(header_frame, text="⚙", command=self.open_settings, fg_color="transparent", hover_color="#374151", border_width=1, border_color="#4B5563", width=40, font=FONT_HEADING)
        btn_settings.pack(side="right", padx=(10, 0))

        btn_mini = ctk.CTkButton(header_frame, text="◱ Mini Mode", command=self.open_mini_mode, fg_color="transparent", hover_color="#374151", border_width=1, border_color="#4B5563", width=100)
        btn_mini.pack(side="right", padx=(10, 0))

        # 2. Profile Action Bar
        action_frame = ctk.CTkFrame(self.root, corner_radius=12)
        action_frame.pack(side="top", fill="x", padx=20, pady=(15, 15))

        inner_action = ctk.CTkFrame(action_frame, fg_color="transparent")
        inner_action.pack(fill="x", padx=15, pady=15)

        profile_list = list(self.profiles.keys()) if self.profiles else ["No Profiles"]
        self.profile_combo = ctk.CTkOptionMenu(inner_action, values=profile_list, command=self.on_profile_select, width=220, font=FONT_BODY)
        self.profile_combo.pack(side="left", padx=(0, 10))
        if self.profiles: self.profile_combo.set(profile_list[0])

        btn_add = ctk.CTkButton(inner_action, text="➕", width=40, fg_color="#007AFF", hover_color="#0056b3", command=self.ask_new_profile)
        btn_add.pack(side="left", padx=(0, 5))

        btn_del = ctk.CTkButton(inner_action, text="🗑", width=40, fg_color="#FF3B30", hover_color="#c92a23", command=self.delete_profile)
        btn_del.pack(side="left", padx=(0, 20))

        btn_refresh = ctk.CTkButton(inner_action, text="⟳ Refresh", command=self.refresh_adapters, fg_color="#4B5563", hover_color="#374151", width=90)
        btn_refresh.pack(side="right", padx=(10, 0))

        # Apply button
        btn_apply = ctk.CTkButton(inner_action, text="Apply", command=self.apply_profile, fg_color="#007AFF", hover_color="#0056b3", width=120, font=FONT_APPLY, corner_radius=8)
        btn_apply.pack(side="right")

        # 3. Scrollable Adapters Area
        self.scrollable_frame = ctk.CTkScrollableFrame(self.root, corner_radius=12, fg_color="transparent")
        self.scrollable_frame.pack(side="top", fill="both", expand=True, padx=15, pady=(0, 15))

        # 4. Toast Notification Frame (Hidden by default)
        self.toast_frame = ctk.CTkFrame(self.root, corner_radius=20, border_width=2)
        self.toast_label = ctk.CTkLabel(self.toast_frame, text="", font=FONT_HEADING)
        self.toast_label.pack(padx=30, pady=10)

    # ==========================================
    # MODERN TOAST NOTIFICATION
    # ==========================================
    def show_toast(self, message, is_error=False):
        color = "#FF3B30" if is_error else "#34C759" 
        self.toast_frame.configure(border_color=color)
        self.toast_label.configure(text=message, text_color=color)
        
        self.toast_frame.place(relx=0.5, rely=0.92, anchor="center")
        
        if self._toast_timer is not None:
            self.root.after_cancel(self._toast_timer)
            
        def hide_toast():
            self.toast_frame.place_forget()
            
        self._toast_timer = self.root.after(3500, hide_toast)

    # ==========================================
    # ADAPTER GRID
    # ==========================================
    def refresh_adapters(self):
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()

        self.adapter_vars.clear()
        self.adapter_cards.clear()
        adapters = self.get_network_adapters()
        
        if not adapters:
            ctk.CTkLabel(self.scrollable_frame, text="No network adapters found.", font=FONT_HEADING).pack(pady=40)
            return

        for i in range(10): 
            self.scrollable_frame.grid_columnconfigure(i, weight=0, uniform="")

        cols = self.settings.get("columns", 2)
        for i in range(cols):
            self.scrollable_frame.grid_columnconfigure(i, weight=1, uniform="equal_width")

        for adapter in adapters:
            self.create_adapter_card(adapter)
            
        self.render_grid()

    def create_adapter_card(self, adapter):
        name = adapter.get('Name', 'Unknown')
        desc = adapter.get('InterfaceDescription', 'Unknown Device')
        status = adapter.get('Status', 'Unknown')

        if status.lower() == "not present": status = "Disabled"

        box = ctk.CTkFrame(self.scrollable_frame, corner_radius=10, border_width=1, border_color="#374151")
        
        text_frame = ctk.CTkFrame(box, fg_color="transparent")
        text_frame.pack(fill="x", padx=15, pady=(15, 5))

        if status == "Up":
            status_color = "#34C759" 
        elif status == "Disabled":
            status_color = "#FF3B30" 
        elif status == "Disconnected":
            status_color = "#8E8E93" 
        else:
            status_color = "#8E8E93"
        
        ctk.CTkLabel(text_frame, text=name, font=FONT_HEADING, anchor="w").pack(fill="x")
        ctk.CTkLabel(text_frame, text=desc, font=FONT_SMALL, text_color="gray", anchor="w").pack(fill="x", pady=(2, 0))
        ctk.CTkLabel(text_frame, text=status, font=FONT_BODY, text_color=status_color, anchor="w").pack(fill="x", pady=(2, 0))

        ctrl_frame = ctk.CTkFrame(box, fg_color="transparent")
        ctrl_frame.pack(fill="x", padx=15, pady=(5, 15))

        var = ctk.StringVar(value="Ignore")
        self.adapter_vars[name] = var

        seg_button = ctk.CTkSegmentedButton(ctrl_frame, values=["Enable", "Ignore", "Disable"], variable=var, selected_color="#007AFF")
        seg_button.pack(fill="x", expand=True)

        self.adapter_cards.append({"name": name, "widget": box})

    def render_grid(self):
        for card in self.adapter_cards:
            card["widget"].grid_forget()

        cols = self.settings.get("columns", 2)
        row, col = 0, 0

        for card in self.adapter_cards:
            card["widget"].grid(row=row, column=col, sticky="nsew", padx=10, pady=10)
            col += 1
            if col >= cols:
                col = 0
                row += 1

    # ==========================================
    # PROFILE MANAGEMENT
    # ==========================================
    def update_profile_combo(self):
        profile_list = list(self.profiles.keys())
        if not profile_list:
            self.profile_combo.configure(values=["No Profiles"])
            self.profile_combo.set("No Profiles")
        else:
            self.profile_combo.configure(values=profile_list)

    def ask_new_profile(self):
        profile_name = self.show_custom_input("New Profile", "Enter new profile name:")
        if profile_name and profile_name.strip():
            profile_name = profile_name.strip()
            profile_data = {name: var.get() for name, var in self.adapter_vars.items()}
            self.profiles[profile_name] = profile_data
            self.save_data()
            self.update_profile_combo()
            self.profile_combo.set(profile_name)
            self.show_toast(f"Profile '{profile_name}' saved successfully!")

    def delete_profile(self):
        profile_name = self.profile_combo.get()
        if not profile_name or profile_name == "No Profiles" or profile_name not in self.profiles: return

        if self.show_custom_askyesno("Confirm Delete", f"Delete profile '{profile_name}'?"):
            del self.profiles[profile_name]
            self.save_data()
            self.update_profile_combo()
            for var in self.adapter_vars.values(): var.set("Ignore")
            self.show_toast("Profile deleted!", is_error=True)

    def on_profile_select(self, profile_name):
        if profile_name in self.profiles:
            profile_data = self.profiles[profile_name]
            for adapter_name, action in profile_data.items():
                if adapter_name in self.adapter_vars:
                    self.adapter_vars[adapter_name].set(action)

    def apply_profile(self, profile_name=None):
        if profile_name is None: profile_name = self.profile_combo.get()
        if not profile_name or profile_name == "No Profiles" or profile_name not in self.profiles:
            self.show_toast("Please select a valid profile.", is_error=True)
            return

        self.root.config(cursor="wait")
        self.root.update()

        profile_data = self.profiles[profile_name]
        for adapter_name, action in profile_data.items():
            if action in ["Enable", "Disable"]:
                self.set_adapter_status(adapter_name, action)

        self.root.config(cursor="")
        self.refresh_adapters()
        self.show_toast(f"Profile '{profile_name}' applied successfully!")

    # ==========================================
    # CUSTOM DIALOGS
    # ==========================================
    def _create_dialog_window(self, title, size="350x200"):
        win = ctk.CTkToplevel(self.root)
        win.title(title)
        win.geometry(size)
        win.attributes("-topmost", True)
        win.resizable(False, False)
        win.update_idletasks()
        x = self.root.winfo_x() + (self.root.winfo_width() // 2) - (win.winfo_width() // 2)
        y = self.root.winfo_y() + (self.root.winfo_height() // 2) - (win.winfo_height() // 2)
        win.geometry(f"+{x}+{y}")
        return win

    def show_custom_askyesno(self, title, message):
        win = self._create_dialog_window(title, "380x180")
        result = ctk.BooleanVar(value=False)
        ctk.CTkLabel(win, text=title, font=FONT_HEADING).pack(pady=(20, 10))
        ctk.CTkLabel(win, text=message, font=FONT_BODY, wraplength=340).pack(pady=(0, 20))
        
        btn_frame = ctk.CTkFrame(win, fg_color="transparent")
        btn_frame.pack()
        
        def set_yes(): result.set(True); win.destroy()
        def set_no(): result.set(False); win.destroy()

        ctk.CTkButton(btn_frame, text="Yes", command=set_yes, width=100, fg_color="#FF3B30", hover_color="#c92a23").pack(side="left", padx=10)
        ctk.CTkButton(btn_frame, text="No", command=set_no, width=100, fg_color="#4B5563").pack(side="left", padx=10)
        
        win.grab_set()
        self.root.wait_window(win)
        return result.get()

    def show_custom_input(self, title, message):
        win = self._create_dialog_window(title, "350x200")
        result = ctk.StringVar(value="")
        ctk.CTkLabel(win, text=title, font=FONT_HEADING).pack(pady=(20, 10))
        ctk.CTkLabel(win, text=message, font=FONT_BODY).pack(pady=(0, 10))
        
        entry = ctk.CTkEntry(win, width=250)
        entry.pack(pady=(0, 20))
        entry.focus()
        
        btn_frame = ctk.CTkFrame(win, fg_color="transparent")
        btn_frame.pack()
        
        def save(): result.set(entry.get()); win.destroy()
        def cancel(): win.destroy()

        ctk.CTkButton(btn_frame, text="Save", command=save, width=100, fg_color="#007AFF").pack(side="left", padx=10)
        ctk.CTkButton(btn_frame, text="Cancel", command=cancel, width=100, fg_color="#4B5563").pack(side="left", padx=10)
        
        win.grab_set()
        self.root.wait_window(win)
        return result.get()

    # ==========================================
    # SETTINGS & ABOUT
    # ==========================================
    def open_settings(self):
        win = self._create_dialog_window("Settings", "350x250")
        ctk.CTkLabel(win, text="⚙ Settings", font=FONT_HEADING).pack(pady=(20, 15))

        # Columns Setting
        frame_cols = ctk.CTkFrame(win, fg_color="transparent")
        frame_cols.pack(fill="x", padx=40, pady=5)
        ctk.CTkLabel(frame_cols, text="Adapters per row:", font=FONT_BODY).pack(side="left")
        cols_var = ctk.StringVar(value=str(self.settings.get("columns", 2)))
        ctk.CTkOptionMenu(frame_cols, values=["1", "2", "3", "4"], variable=cols_var, width=80).pack(side="right")

        # Backup Settings
        frame_backup = ctk.CTkFrame(win, fg_color="transparent")
        frame_backup.pack(fill="x", padx=40, pady=15)
        ctk.CTkButton(frame_backup, text="📥 Import", width=100, fg_color="#4B5563", command=self.import_profiles).pack(side="left")
        ctk.CTkButton(frame_backup, text="📤 Export", width=100, fg_color="#4B5563", command=self.export_profiles).pack(side="right")

        def save():
            self.settings["columns"] = int(cols_var.get())
            self.save_data()
            self.refresh_adapters()
            win.destroy()
            self.show_toast("Settings saved!")

        ctk.CTkButton(win, text="Save & Close", command=save, fg_color="#007AFF", width=150).pack(pady=15)
        win.grab_set()

    def export_profiles(self):
        filepath = filedialog.asksaveasfilename(defaultextension=".json", filetypes=[("JSON Files", "*.json")], title="Export Profiles")
        if filepath:
            with open(filepath, "w", encoding="utf-8") as f:
                json.dump({"profiles": self.profiles, "settings": self.settings}, f, indent=4)
            self.show_toast("Profiles exported!")

    def import_profiles(self):
        filepath = filedialog.askopenfilename(filetypes=[("JSON Files", "*.json")], title="Import Profiles")
        if filepath:
            if self.load_data(filepath):
                self.save_data() 
                self.update_profile_combo()
                self.refresh_adapters()
                self.show_toast("Profiles imported successfully!")
            else:
                self.show_toast("Invalid backup file!", is_error=True)

    def open_about(self):
        win = self._create_dialog_window("About", "350x260")
        ctk.CTkLabel(win, text="BlueFalcon Adapter", font=("Segoe UI", 22, "bold"), text_color="#007AFF").pack(pady=(20, 0))
        ctk.CTkLabel(win, text="Version 9.1", font=FONT_SMALL, text_color="gray").pack()
        
        desc = "A modern Windows utility to manage\nNetwork Adapters via Custom Profiles."
        ctk.CTkLabel(win, text=desc, justify="center", font=FONT_BODY).pack(pady=15)

        ctk.CTkLabel(win, text="Developer: BlueFalcon", font=FONT_HEADING).pack()
        ctk.CTkLabel(win, text="bluefalcon2270@gmail.com", font=FONT_BODY).pack()
        win.grab_set()

    # ==========================================
    # MINI MODE
    # ==========================================
    def open_mini_mode(self):
        self.root.withdraw()
        if self.mini_window is not None: self.mini_window.destroy()

        self.mini_window = ctk.CTkToplevel(self.root)
        self.mini_window.title("Mini")
        self.mini_window.geometry("300x160")
        self.mini_window.attributes("-topmost", True)
        self.mini_window.resizable(False, False)
        self.mini_window.protocol("WM_DELETE_WINDOW", self.close_entire_app)

        main_frame = ctk.CTkFrame(self.mini_window, corner_radius=15)
        main_frame.pack(fill="both", expand=True, padx=10, pady=10)

        profile_list = list(self.profiles.keys()) if self.profiles else ["No Profiles"]
        self.mini_combo = ctk.CTkOptionMenu(main_frame, values=profile_list, font=FONT_BODY)
        self.mini_combo.pack(fill="x", padx=15, pady=(20, 15))
        
        current_profile = self.profile_combo.get()
        if current_profile and current_profile != "No Profiles":
            self.mini_combo.set(current_profile)

        btn_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        btn_frame.pack(fill="x", padx=15)

        ctk.CTkButton(btn_frame, text="Apply", command=self.apply_from_mini, fg_color="#007AFF", hover_color="#0056b3", width=110, font=FONT_APPLY).pack(side="left")
        ctk.CTkButton(btn_frame, text="⤢ Full", command=self.close_mini_mode, fg_color="#4B5563", width=110).pack(side="right")

    def apply_from_mini(self):
        profile_name = self.mini_combo.get()
        if profile_name and profile_name != "No Profiles":
            self.mini_window.config(cursor="wait")
            self.mini_window.update()
            self.profile_combo.set(profile_name)
            self.apply_profile(profile_name)
            self.mini_window.config(cursor="")

    def close_mini_mode(self):
        if self.mini_window:
            self.mini_window.destroy()
            self.mini_window = None
        self.root.deiconify()

    def close_entire_app(self):
        self.root.destroy()
        sys.exit()

if __name__ == "__main__":
    if not is_admin():
        print("Requesting Administrator privileges...")
        ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, " ".join(sys.argv), None, 1)
        sys.exit()

    root = ctk.CTk()
    app = BlueAdapterApp(root)
    root.mainloop()