import customtkinter as ctk
import threading
import tkinter.messagebox as messagebox
from .components.folder_selector import FolderSelector
from .components.preview_panel import PreviewPanel
from .components.control_panel import ControlPanel
from .settings_window import SettingsWindow
from ..core.file_organizer import FileOrganizer
from ..utils.logger import setup_logger

logger = setup_logger("Sortify_GUI")

class MainWindow(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Window Setup
        self.title("Sortify - 智能文件整理助手")
        self.geometry("800x600")
        self.minsize(600, 500)
        
        # Configure Grid
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=0) # Folder Selector
        self.grid_rowconfigure(1, weight=1) # Preview Panel
        self.grid_rowconfigure(2, weight=0) # Control Panel

        # Core Logic
        self.organizer = FileOrganizer() # ConfigManager is created internally
        self.current_folder = None
        self.preview_data = {}
        self.settings_window = None

        # --- Folder Selector (Now contains Settings button) ---
        self.folder_selector = FolderSelector(
            self, 
            on_folder_selected=self.on_folder_selected,
            on_settings_click=self.open_settings
        )
        self.folder_selector.grid(row=0, column=0, padx=20, pady=20, sticky="ew")

        self.preview_panel = PreviewPanel(self)
        self.preview_panel.grid(row=1, column=0, padx=20, pady=(0, 20), sticky="nsew")

        self.control_panel = ControlPanel(self, on_start=self.start_organization)
        self.control_panel.grid(row=2, column=0, padx=20, pady=(0, 20), sticky="ew")

        # Center Window safely after initialization
        self.after(10, self._center_window)

    def _center_window(self):
        try:
            self.update_idletasks()
            width = 800
            height = 600
            
            # Traditional Centering (Primary Screen)
            x = (self.winfo_screenwidth() - width) // 2
            y = (self.winfo_screenheight() - height) // 2
            
            # Ensure x/y are not negative
            x = max(0, x)
            y = max(0, y)
            
            self.geometry(f"{width}x{height}+{x}+{y}")
        except Exception as e:
            logger.error(f"Failed to center window: {e}")

    def open_settings(self):
        if self.settings_window is None or not self.settings_window.winfo_exists():
            self.settings_window = SettingsWindow(
                self, 
                self.organizer.config_manager,
                on_close=self._on_settings_changed
            )
        else:
            self.settings_window.focus()

    def _on_settings_changed(self):
        """Called when settings are saved/reset to refresh preview."""
        self.organizer.reload_config()
        if self.current_folder:
            # Refresh preview with new rules
            self.on_folder_selected(self.current_folder)

    def on_folder_selected(self, folder_path: str):
        """Callback when a folder is selected."""
        logger.info(f"Folder selected: {folder_path}")
        self.current_folder = folder_path
        
        # Run scan
        self.preview_data = self.organizer.scan_directory(folder_path)
        self.preview_panel.update_preview(self.preview_data)
        
        if self.preview_data:
            self.control_panel.enable_start()
            self.control_panel.status_label.configure(text="准备就绪")
        else:
            self.control_panel.status_label.configure(text="文件夹为空或没有匹配的文件")

    def start_organization(self):
        """Starts the organization process in a separate thread."""
        if not self.current_folder:
            return
            
        # Confirm action
        if not messagebox.askyesno("确认", "确定要开始整理文件吗？\n文件将被移动到分类文件夹中。"):
            return

        self.control_panel.set_running_state(True)
        
        # Run in thread to prevent UI freezing
        thread = threading.Thread(target=self._run_organization_thread)
        thread.start()

    def _run_organization_thread(self):
        """Threaded execution of organization."""
        try:
            stats = self.organizer.organize_files(
                self.current_folder, 
                callback=self._update_progress_from_thread
            )
            
            # Update UI on completion
            self.after(0, lambda: self._on_organization_complete(stats))
            
        except Exception as e:
            logger.error(f"Organization failed: {e}")
            self.after(0, lambda: messagebox.showerror("错误", f"整理过程中由于错误中断:\n{e}"))
            self.after(0, lambda: self.control_panel.set_running_state(False))

    def _update_progress_from_thread(self, current, total, message):
        """Update progress bar from thread safely."""
        self.after(0, lambda: self.control_panel.update_progress(current, total, message))

    def _on_organization_complete(self, stats):
        """Called when organization finishes."""
        self.control_panel.set_finished_state()
        
        # Refresh preview to show empty state (or remaining files)
        self.on_folder_selected(self.current_folder)
        
        msg = "整理完成!\n\n" + "\n".join([f"{k}: {v} 个文件" for k, v in stats.items()])
        messagebox.showinfo("成功", msg)
