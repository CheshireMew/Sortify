import customtkinter as ctk
from tkinter import messagebox
from typing import Callable, Optional
from ..config.config_manager import ConfigManager

class SettingsWindow(ctk.CTkToplevel):
    """
    Window for managing file classification rules.
    """
    def __init__(self, parent, config_manager: ConfigManager, on_close: Optional[Callable] = None):
        super().__init__(parent)
        self.config_manager = config_manager
        self.on_close_callback = on_close
        
        self.title("Sortify - 设置")
        self.geometry("700x500")
        
        # Window behavior configuration
        self.transient(parent)    # Link to parent
        self.lift()               # Bring to top
        self.focus_force()        # Grab focus
        self.grab_set()           # Make modal (prevent interaction with main window)
        
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # --- Sidebar (Categories) ---
        self.sidebar = ctk.CTkFrame(self, width=200, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_rowconfigure(1, weight=1)

        self.sidebar_label = ctk.CTkLabel(self.sidebar, text="分类管理", font=("Roboto", 16, "bold"))
        self.sidebar_label.grid(row=0, column=0, padx=20, pady=(20, 10))

        self.category_list = ctk.CTkScrollableFrame(self.sidebar, label_text=None) # Removed label for cleaner look
        self.category_list.grid(row=1, column=0, padx=10, pady=0, sticky="nsew")

        # Sidebar Actions Frame
        self.sidebar_actions = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        self.sidebar_actions.grid(row=2, column=0, padx=10, pady=20, sticky="ew")
        self.sidebar_actions.grid_columnconfigure(0, weight=1)

        self.add_cat_btn = ctk.CTkButton(self.sidebar_actions, text="+ 新增分类", command=self._add_category_dialog)
        self.add_cat_btn.grid(row=0, column=0, pady=(0, 10), sticky="ew")

        self.reset_btn = ctk.CTkButton(
            self.sidebar_actions, 
            text="重置默认设置", 
            fg_color="transparent",
            border_width=1,
            text_color=("gray10", "gray90"),
            hover_color=("gray75", "gray25"),
            command=self._reset_defaults
        )
        self.reset_btn.grid(row=1, column=0, sticky="ew")

        # --- Main Content (Rule Editor) ---
        self.content = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent")
        self.content.grid(row=0, column=1, sticky="nsew", padx=30, pady=30)
        self.content.grid_columnconfigure(0, weight=1)
        self.content.grid_rowconfigure(2, weight=1)

        self.selected_category_var = ctk.StringVar(value="")
        
        # Header
        self.header_label = ctk.CTkLabel(
            self.content, 
            textvariable=self.selected_category_var, 
            font=("Roboto", 24, "bold"),
            anchor="w"
        )
        self.header_label.grid(row=0, column=0, sticky="w", pady=(0, 20))

        # Helper text
        self.helper_label = ctk.CTkLabel(
            self.content, 
            text="该分类包含的文件后缀名 (用逗号分隔):",
            font=("Roboto", 14),
            text_color="gray",
            anchor="w"
        )
        self.helper_label.grid(row=1, column=0, sticky="w", pady=(0, 5))

        # Text Area
        self.extensions_text = ctk.CTkTextbox(self.content, height=200, font=("Consolas", 14))
        self.extensions_text.grid(row=2, column=0, sticky="nsew", pady=(0, 20))

        # Action Buttons
        self.actions_frame = ctk.CTkFrame(self.content, fg_color="transparent")
        self.actions_frame.grid(row=3, column=0, sticky="ew")
        
        self.delete_btn = ctk.CTkButton(
            self.actions_frame, 
            text="删除分类", 
            fg_color="#EF5350", # Lighter red
            hover_color="#D32F2F",
            command=self._delete_current_category,
            width=100
        )
        self.delete_btn.pack(side="left")
        
        self.save_btn = ctk.CTkButton(
            self.actions_frame, 
            text="保存更改", 
            command=self._save_current_category,
            width=100,
            height=35
        )
        self.save_btn.pack(side="right")

        # State
        self.category_buttons = {}
        self.current_cat_name = None
        self._refresh_category_list()
        
        if self.category_buttons:
            first_cat = list(self.category_buttons.keys())[0]
            self._select_category(first_cat)

    def _refresh_category_list(self):
        """Rebuilds the sidebar list."""
        for btn in self.category_buttons.values():
            btn.destroy()
        self.category_buttons.clear()
        
        categories = sorted(self.config_manager.categories.keys())
        for cat in categories:
            btn = ctk.CTkButton(
                self.category_list, 
                text=cat, 
                fg_color="transparent", 
                text_color=("gray10", "gray90"),
                border_width=1,
                anchor="w",
                command=lambda c=cat: self._select_category(c)
            )
            btn.pack(fill="x", pady=2)
            self.category_buttons[cat] = btn

    def _select_category(self, name: str):
        """Loads a category into the editor."""
        # Auto-save previous category if exists
        if self.current_cat_name and self.current_cat_name != name:
            self._save_changes_internal(silent=True)

        self.current_cat_name = name
        self.selected_category_var.set(f"编辑: {name}")
        
        # Reset styles
        for n, btn in self.category_buttons.items():
            if n == name:
                btn.configure(fg_color=("gray75", "gray25"))
            else:
                btn.configure(fg_color="transparent")
        
        # Load extensions
        extensions = self.config_manager.categories.get(name, set())
        text_content = ", ".join(sorted(extensions))
        self.extensions_text.delete("0.0", "end")
        self.extensions_text.insert("0.0", text_content)

    def _save_current_category(self):
        """Manual save button click."""
        if self._save_changes_internal():
             # Notify main window to reload rules immediately
            if self.on_close_callback:
                self.on_close_callback()
            
            # Show non-intrusive feedback
            self._show_save_success()

    def _show_save_success(self):
        """Temporarily changes button text to indicate success."""
        original_text = "保存更改"
        original_color = ["#3B8ED0", "#1F6AA5"] # Default theme colors (Light, Dark)
        
        self.save_btn.configure(text="✅ 已保存", fg_color="#2EA043") # GitHub Green
        
        # Revert after 1 second
        self.save_btn.after(1000, lambda: self.save_btn.configure(text=original_text, fg_color=original_color))

    def _save_changes_internal(self, silent: bool = True) -> bool:
        """
        Saves the text content to the config manager.
        Returns True if successful.
        """
        if not self.current_cat_name:
            return False
            
        raw_text = self.extensions_text.get("0.0", "end").strip()
        # Parse extensions
        extensions = set()
        for item in raw_text.replace("\n", ",").split(","):
            item = item.strip()
            if item:
                if not item.startswith("."):
                    item = "." + item
                extensions.add(item.lower())
                
        self.config_manager.update_category(self.current_cat_name, extensions)
        
        return True

    def _delete_current_category(self):
        if not self.current_cat_name:
            return
            
        if messagebox.askyesno("确认", f"确定要删除分类 '{self.current_cat_name}' 吗？"):
            self.config_manager.delete_category(self.current_cat_name)
            self._refresh_category_list()
            self.extensions_text.delete("0.0", "end")
            self.selected_category_var.set("")
            self.current_cat_name = None
            
            if self.on_close_callback:
                self.on_close_callback()

    def _add_category_dialog(self):
        dialog = ctk.CTkInputDialog(text="请输入新分类名称:", title="新增分类")
        new_name = dialog.get_input()
        if new_name:
            new_name = new_name.strip()
            if new_name in self.config_manager.categories:
                messagebox.showerror("错误", "该分类已存在")
                return
                
            # Create empty
            self.config_manager.update_category(new_name, set())
            self._refresh_category_list()
            self._select_category(new_name)

    def _reset_defaults(self):
        if messagebox.askyesno("警告", "确定要重置所有设置吗？这将丢失您的自定义配置。"):
            self.config_manager.reset_to_defaults()
            self._refresh_category_list()
            if self.category_buttons:
                self._select_category(list(self.category_buttons.keys())[0])
            if self.on_close_callback:
                self.on_close_callback()
