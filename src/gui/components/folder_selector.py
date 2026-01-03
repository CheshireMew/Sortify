import customtkinter as ctk
from typing import Callable

class FolderSelector(ctk.CTkFrame):
    """
    Component for selecting the source directory.
    """
    def __init__(self, master, on_folder_selected: Callable[[str], None], on_settings_click: Callable = None, **kwargs):
        super().__init__(master, **kwargs)
        self.on_folder_selected = on_folder_selected
        self.on_settings_click = on_settings_click
        
        self.grid_columnconfigure(0, weight=1)
        
        # Title
        self.label = ctk.CTkLabel(self, text="选择要整理的文件夹:", anchor="w")
        self.label.grid(row=0, column=0, padx=10, pady=(10, 0), sticky="ew")
        
        # Path Entry (Read-only mostly, but visual)
        self.path_entry = ctk.CTkEntry(self, placeholder_text="尚未选择文件夹...")
        self.path_entry.grid(row=1, column=0, padx=10, pady=(5, 10), sticky="ew")
        
        # Browse Button
        self.browse_btn = ctk.CTkButton(
            self, 
            text="浏览...", 
            command=self._browse_folder,
            width=80
        )
        self.browse_btn.grid(row=1, column=1, padx=(10, 5), pady=(5, 10))

        # Settings Button
        self.settings_btn = ctk.CTkButton(
            self,
            text="⚙️",
            width=40,
            command=self._on_settings,
            fg_color="gray"
        )
        self.settings_btn.grid(row=1, column=2, padx=(0, 10), pady=(5, 10))

    def _on_settings(self):
        if self.on_settings_click:
            self.on_settings_click()

    def _browse_folder(self):
        folder_path = ctk.filedialog.askdirectory()
        if folder_path:
            self.path_entry.delete(0, "end")
            self.path_entry.insert(0, folder_path)
            # Trigger callback
            if self.on_folder_selected:
                self.on_folder_selected(folder_path)
                
    def get_path(self) -> str:
        return self.path_entry.get()
