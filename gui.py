# ==========================================
# BlueFalcon Windows NetAdapter - GUI Engine
# Version: 9.6
# Developer: BlueFalcon
# ==========================================

import customtkinter as ctk
import sys
import webbrowser
import json
from tkinter import filedialog
from core import AdapterCore, resource_path

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

FONT_HEADING = ("Segoe UI", 15, "bold")
FONT_BODY = ("Segoe UI", 13)
FONT_SMALL = ("Segoe UI", 11)
FONT_APPLY = ("Segoe UI", 14, "bold")

class BlueAdapterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("BlueFalcon Windows NetAdapter v9.6")
        self.root.geometry("920x850")
        self.root.minsize(800, 700)
        
        try:
            self.root.iconbitmap(resource_path("icon.ico"))
        except:
            pass

        self.core = AdapterCore()
        
        self.adapter_vars = {} 
        self.adapter_cards = [] 
        self.mini_window = None
        self._toast_timer = None
        
        # Live Apply state (Defaulted safely to OFF)
        self.live_apply_var = ctk.BooleanVar(value=False)

        self.build_main_ui()
        self.refresh_adapters()

    # ==========================================
    # UI BUILDING
    # ==========================================
    def build_main_ui(self):
        # 1. Main Header
        header_frame = ctk.CTkFrame(self.root, fg_color="transparent")
        header_frame.pack(side="top", fill="x", padx=20, pady=(20, 0))

        title_frame = ctk.CTkFrame(header_frame, fg_color="transparent")
        title_frame.pack(side="left")

        ctk.CTkLabel(title_frame, text="🌐", font=("Segoe UI", 26)).pack(side="left", padx=(0, 8))
        ctk.CTkLabel(title_frame, text="BlueFalcon Windows NetAdapter", font=("Segoe UI", 22, "bold"), text_color="#007AFF").pack(side="left", padx=(0, 6))
        ctk.CTkLabel(title_frame, text="v9.6", font=("Segoe UI", 14, "bold"), text_color="#8E8E93").pack(side="left", pady=(6, 0)) 

        # Consolidated Preferences Button
        btn_prefs = ctk.CTkButton(header_frame, text="⚙ Preferences", command=self.open_preferences, fg_color="transparent", hover_color="#374151", border_width=1, border_color="#4B5563", width=110, font=FONT_BODY)
        btn_prefs.pack(side="right", padx=(10, 0))

        btn_mini = ctk.CTkButton(header_frame, text="◱ Mini Mode", command=self.open_mini_mode, fg_color="transparent", hover_color="#374151", border_width=1, border_color="#4B5563", width=100, font=FONT_BODY)
        btn_mini.pack(side="right", padx=(10, 0))

        # 2. Profile Action Bar
        action_frame = ctk.CTkFrame(self.root, corner_radius=12)
        action_frame.pack(side="top", fill="x", padx=20, pady=(15, 15))

        inner_action = ctk.CTkFrame(action_frame, fg_color="transparent")
        inner_action.pack(fill="x", padx=15, pady=15)

        profile_list = list(self.core.profiles.keys()) if self.core.profiles else ["No Profiles"]
        self.profile_combo = ctk.CTkOptionMenu(inner_action, values=profile_list, command=self.on_profile_select, width=190, font=FONT_BODY)
        self.profile_combo.pack(side="left", padx=(0, 10))
        if self.core.profiles: self.profile_combo.set(profile_list[0])

        ctk.CTkButton(inner_action, text="➕", width=38, fg_color="#007AFF", hover_color="#0056b3", command=self.ask_new_profile).pack(side="left", padx=(0, 5))
        ctk.CTkButton(inner_action, text="🗑", width=38, fg_color="#FF3B30", hover_color="#c92a23", command=self.delete_profile).pack(side="left", padx=(0, 15))

        # LIVE Toggle Switch
        self.live_switch = ctk.CTkSwitch(inner_action, text="⚡ Live Apply", variable=self.live_apply_var, command=self.on_live_toggle_flip, font=FONT_BODY, progress_color="#FF9500")
        self.live_switch.pack(side="left", padx=(10, 0))

        # Master Apply button
        self.btn_apply = ctk.CTkButton(inner_action, text="Apply Profile", command=self.apply_profile, fg_color="#007AFF", hover_color="#0056b3", width=120, font=FONT_APPLY, corner_radius=8)
        self.btn_apply.pack(side="right")

        ctk.CTkButton(inner_action, text="⟳ Refresh", command=self.refresh_adapters, fg_color="#4B5563", hover_color="#374151", width=85).pack(side="right", padx=(0, 10))

        # 3. Scrollable Area & Toast
        self.scrollable_frame = ctk.CTkScrollableFrame(self.root, corner_radius=12, fg_color="transparent")
        self.scrollable_frame.pack(side="top", fill="both", expand=True, padx=15, pady=(0, 15))

        self.toast_frame = ctk.CTkFrame(self.root, corner_radius=20, border_width=2)
        self.toast_label = ctk.CTkLabel(self.toast_frame, text="", font=FONT_HEADING)
        self.toast_label.pack(padx=30, pady=10)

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

    def on_live_toggle_flip(self):
        if self.live_apply_var.get():
            self.btn_apply.configure(state="disabled", fg_color="#374151")
            self.show_toast("Live Mode: Switches act immediately!", is_error=False)
        else:
            self.btn_apply.configure(state="normal", fg_color="#007AFF")
            self.show_toast("Staging Mode: Craft profiles safely.", is_error=False)

    # ==========================================
    # ADAPTER CARDS & LIVE LOGIC
    # ==========================================
    def refresh_adapters(self):
        for widget in self.scrollable_frame.winfo_children(): widget.destroy()
        self.adapter_vars.clear()
        self.adapter_cards.clear()
        
        adapters = self.core.get_network_adapters()
        if not adapters:
            ctk.CTkLabel(self.scrollable_frame, text="No network adapters found.", font=FONT_HEADING).pack(pady=40)
            return

        for i in range(10): self.scrollable_frame.grid_columnconfigure(i, weight=0, uniform="")
        cols = self.core.settings.get("columns", 2)
        for i in range(cols): self.scrollable_frame.grid_columnconfigure(i, weight=1, uniform="equal_width")

        for adapter in adapters: self.create_adapter_card(adapter)
        self.render_grid()

    def create_adapter_card(self, adapter):
        name = adapter.get('Name', 'Unknown')
        desc = adapter.get('InterfaceDescription', 'Unknown Device')
        status = adapter.get('Status', 'Unknown')
        if status.lower() == "not present": status = "Disabled"

        box = ctk.CTkFrame(self.scrollable_frame, corner_radius=10, border_width=1, border_color="#374151")
        text_frame = ctk.CTkFrame(box, fg_color="transparent")
        text_frame.pack(fill="x", padx=15, pady=(15, 5))

        status_color = "#34C759" if status == "Up" else "#FF3B30" if status == "Disabled" else "#8E8E93"
        
        ctk.CTkLabel(text_frame, text=name, font=FONT_HEADING, anchor="w").pack(fill="x")
        ctk.CTkLabel(text_frame, text=desc, font=FONT_SMALL, text_color="gray", anchor="w").pack(fill="x", pady=(2, 0))
        
        # Save reference to the live status label!
        lbl_status = ctk.CTkLabel(text_frame, text=status, font=FONT_BODY, text_color=status_color, anchor="w")
        lbl_status.pack(fill="x", pady=(2, 0))

        ctrl_frame = ctk.CTkFrame(box, fg_color="transparent")
        ctrl_frame.pack(fill="x", padx=15, pady=(5, 15))

        var = ctk.StringVar(value="Ignore")
        self.adapter_vars[name] = var

        # Bind live action hook
        seg_button = ctk.CTkSegmentedButton(ctrl_frame, values=["Enable", "Ignore", "Disable"], variable=var, selected_color="#007AFF",
                                            command=lambda val, adp=name: self.on_card_segment_hit(adp, val))
        seg_button.pack(fill="x", expand=True)

        self.adapter_cards.append({"name": name, "widget": box, "status_label": lbl_status})

    def on_card_segment_hit(self, adapter_name, action):
        if self.live_apply_var.get() and action in ["Enable", "Disable"]:
            self.root.config(cursor="wait")
            self.root.update()
            
            # Fire command silently
            self.core.set_adapter_status(adapter_name, action)
            
            # Optimistic UI update (Bypasses 1.2s PowerShell global lag)
            for card in self.adapter_cards:
                if card["name"] == adapter_name:
                    if action == "Enable":
                        card["status_label"].configure(text="Up", text_color="#34C759")
                    elif action == "Disable":
                        card["status_label"].configure(text="Disabled", text_color="#FF3B30")
                    break

            self.root.config(cursor="")
            self.show_toast(f"Hardware switch: {adapter_name} -> {action}")

    def render_grid(self):
        for card in self.adapter_cards: card["widget"].grid_forget()
        cols, row, col = self.core.settings.get("columns", 2), 0, 0
        for card in self.adapter_cards:
            card["widget"].grid(row=row, column=col, sticky="nsew", padx=10, pady=10)
            col += 1
            if col >= cols: col, row = 0, row + 1

    # ==========================================
    # MODAL PREFERENCES & REPO LINK
    # ==========================================
    def open_preferences(self):
        win = self._create_dialog_window("Preferences Hub", "420x350")

        tabview = ctk.CTkTabview(win, width=380, height=270)
        tabview.pack(padx=20, pady=(10, 10))

        tab_gen = tabview.add("General")
        tab_abt = tabview.add("About")

        # --- General Tab ---
        frame_cols = ctk.CTkFrame(tab_gen, fg_color="transparent")
        frame_cols.pack(fill="x", padx=20, pady=(20, 10))
        ctk.CTkLabel(frame_cols, text="Adapters per row:", font=FONT_BODY).pack(side="left")
        cols_var = ctk.StringVar(value=str(self.core.settings.get("columns", 2)))
        ctk.CTkOptionMenu(frame_cols, values=["1", "2", "3", "4"], variable=cols_var, width=80).pack(side="right")

        frame_backup = ctk.CTkFrame(tab_gen, fg_color="transparent")
        frame_backup.pack(fill="x", padx=20, pady=20)
        ctk.CTkButton(frame_backup, text="📥 Import Backup", width=130, fg_color="#4B5563", command=self.import_profiles).pack(side="left")
        ctk.CTkButton(frame_backup, text="📤 Export Backup", width=130, fg_color="#4B5563", command=self.export_profiles).pack(side="right")

        def save_prefs():
            self.core.settings["columns"] = int(cols_var.get())
            self.core.save_data()
            self.refresh_adapters()
            win.destroy()
            self.show_toast("Preferences applied successfully!")

        ctk.CTkButton(tab_gen, text="Save Settings", command=save_prefs, fg_color="#007AFF", width=160).pack(pady=(10, 0))

        # --- About Tab ---
        ctk.CTkLabel(tab_abt, text="BlueFalcon Windows NetAdapter", font=("Segoe UI", 20, "bold"), text_color="#007AFF").pack(pady=(15, 2))
        ctk.CTkLabel(tab_abt, text="Version 9.6 (MVC Build)", font=FONT_SMALL, text_color="gray").pack()

        ctk.CTkLabel(tab_abt, text="Developed by BlueFalcon\nbluefalcon2270@gmail.com", justify="center", font=FONT_BODY).pack(pady=12)

        repo_url = "https://github.com/bluefalcon2270/bluefalcon-windows-netadapter"
        btn_repo = ctk.CTkButton(tab_abt, text="⭐ Open GitHub Repository", fg_color="#24292e", hover_color="#1b1f23", font=FONT_APPLY,
                                 command=lambda: webbrowser.open(repo_url))
        btn_repo.pack(pady=(8, 0))

        win.grab_set()

    def export_profiles(self):
        fp = filedialog.asksaveasfilename(defaultextension=".json", filetypes=[("JSON", "*.json")], title="Export")
        if fp:
            with open(fp, "w", encoding="utf-8") as f: json.dump({"profiles": self.core.profiles, "settings": self.core.settings}, f, indent=4)
            self.show_toast("Backup exported!")

    def import_profiles(self):
        fp = filedialog.askopenfilename(filetypes=[("JSON", "*.json")], title="Import")
        if fp:
            if self.core.load_data(fp):
                self.core.save_data() 
                self.update_profile_combo()
                self.refresh_adapters()
                self.show_toast("Profiles successfully imported!")
            else: self.show_toast("Corrupt backup file!", is_error=True)

    # ==========================================
    # PROFILES & DIALOGS
    # ==========================================
    def update_profile_combo(self):
        plist = list(self.core.profiles.keys())
        if not plist:
            self.profile_combo.configure(values=["No Profiles"])
            self.profile_combo.set("No Profiles")
        else: self.profile_combo.configure(values=plist)

    def ask_new_profile(self):
        pname = self.show_custom_input("Save Profile", "Assign profile title:")
        if pname and pname.strip():
            pname = pname.strip()
            self.core.profiles[pname] = {name: var.get() for name, var in self.adapter_vars.items()}
            self.core.save_data()
            self.update_profile_combo()
            self.profile_combo.set(pname)
            self.show_toast(f"Profile '{pname}' committed!")

    def delete_profile(self):
        pname = self.profile_combo.get()
        if not pname or pname == "No Profiles" or pname not in self.core.profiles: return
        if self.show_custom_askyesno("Confirm Deletion", f"Permanently wipe '{pname}'?"):
            del self.core.profiles[pname]
            self.core.save_data()
            self.update_profile_combo()
            for var in self.adapter_vars.values(): var.set("Ignore")
            self.show_toast("Profile erased.", is_error=True)

    def on_profile_select(self, pname):
        if pname in self.core.profiles:
            for adp_name, act in self.core.profiles[pname].items():
                if adp_name in self.adapter_vars: self.adapter_vars[adp_name].set(act)

    def apply_profile(self, pname=None):
        if self.live_apply_var.get(): return # Safety lock
        if pname is None: pname = self.profile_combo.get()
        if not pname or pname == "No Profiles" or pname not in self.core.profiles: return

        self.root.config(cursor="wait")
        self.root.update()
        for adp_name, act in self.core.profiles[pname].items():
            if act in ["Enable", "Disable"]: self.core.set_adapter_status(adp_name, act)
        self.root.config(cursor="")
        self.refresh_adapters()
        self.show_toast(f"Deployed profile: {pname}")

    def _create_dialog_window(self, title, size="350x200"):
        win = ctk.CTkToplevel(self.root)
        win.title(title)
        try: win.after(200, lambda: win.iconbitmap(resource_path("icon.ico")))
        except Exception: pass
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
        res = ctk.BooleanVar(value=False)
        ctk.CTkLabel(win, text=title, font=FONT_HEADING).pack(pady=(20, 10))
        ctk.CTkLabel(win, text=message, font=FONT_BODY, wraplength=340).pack(pady=(0, 20))
        bframe = ctk.CTkFrame(win, fg_color="transparent")
        bframe.pack()
        def s_yes(): res.set(True); win.destroy()
        def s_no(): res.set(False); win.destroy()
        ctk.CTkButton(bframe, text="Yes", command=s_yes, width=100, fg_color="#FF3B30", hover_color="#c92a23").pack(side="left", padx=10)
        ctk.CTkButton(bframe, text="No", command=s_no, width=100, fg_color="#4B5563").pack(side="left", padx=10)
        win.grab_set()
        self.root.wait_window(win)
        return res.get()

    def show_custom_input(self, title, message):
        win = self._create_dialog_window(title, "350x200")
        res = ctk.StringVar(value="")
        ctk.CTkLabel(win, text=title, font=FONT_HEADING).pack(pady=(20, 10))
        ctk.CTkLabel(win, text=message, font=FONT_BODY).pack(pady=(0, 10))
        ent = ctk.CTkEntry(win, width=250)
        ent.pack(pady=(0, 20))
        ent.focus()
        bframe = ctk.CTkFrame(win, fg_color="transparent")
        bframe.pack()
        def save(): res.set(ent.get()); win.destroy()
        def cancel(): win.destroy()
        ctk.CTkButton(bframe, text="Save", command=save, width=100, fg_color="#007AFF").pack(side="left", padx=10)
        ctk.CTkButton(bframe, text="Cancel", command=cancel, width=100, fg_color="#4B5563").pack(side="left", padx=10)
        win.grab_set()
        self.root.wait_window(win)
        return res.get()

    def open_mini_mode(self):
        self.root.withdraw()
        if self.mini_window is not None: self.mini_window.destroy()
        self.mini_window = ctk.CTkToplevel(self.root)
        self.mini_window.title("Mini")
        self.mini_window.geometry("300x160")
        self.mini_window.resizable(False, False)
        self.mini_window.attributes("-topmost", True)
        self.mini_window.protocol("WM_DELETE_WINDOW", self.close_entire_app)
        
        try: self.mini_window.after(200, lambda: self.mini_window.iconbitmap(resource_path("icon.ico")))
        except Exception: pass

        mf = ctk.CTkFrame(self.mini_window, corner_radius=15)
        mf.pack(fill="both", expand=True, padx=10, pady=10)

        plist = list(self.core.profiles.keys()) if self.core.profiles else ["No Profiles"]
        self.mini_combo = ctk.CTkOptionMenu(mf, values=plist, font=FONT_BODY)
        self.mini_combo.pack(fill="x", padx=15, pady=(20, 15))
        
        cur = self.profile_combo.get()
        if cur and cur != "No Profiles": self.mini_combo.set(cur)

        bf = ctk.CTkFrame(mf, fg_color="transparent")
        bf.pack(fill="x", padx=15)
        ctk.CTkButton(bf, text="Apply", command=self.apply_from_mini, fg_color="#007AFF", hover_color="#0056b3", width=110, font=FONT_APPLY).pack(side="left")
        ctk.CTkButton(bf, text="⤢ Full", command=self.close_mini_mode, fg_color="#4B5563", width=110).pack(side="right")

    def apply_from_mini(self):
        pname = self.mini_combo.get()
        if pname and pname != "No Profiles":
            self.mini_window.config(cursor="wait")
            self.mini_window.update()
            self.profile_combo.set(pname)
            self.apply_profile(pname)
            self.mini_window.config(cursor="")

    def close_mini_mode(self):
        if self.mini_window: self.mini_window.destroy(); self.mini_window = None
        self.root.deiconify()

    def close_entire_app(self):
        self.root.destroy()
        sys.exit()