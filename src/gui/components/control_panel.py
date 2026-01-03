import customtkinter as ctk
from typing import Callable

class ControlPanel(ctk.CTkFrame):
    """
    Component for user actions and progress feedback.
    """
    def __init__(self, master, on_start: Callable, **kwargs):
        super().__init__(master, **kwargs)
        self.on_start = on_start
        
        self.grid_columnconfigure(0, weight=1)
        
        # Progress Bar
        self.progress_bar = ctk.CTkProgressBar(self)
        self.progress_bar.grid(row=0, column=0, columnspan=2, padx=20, pady=(10, 5), sticky="ew")
        self.progress_bar.set(0)
        
        # Status Label
        self.status_label = ctk.CTkLabel(self, text="准备就绪")
        self.status_label.grid(row=1, column=0, columnspan=2, padx=20, pady=(0, 10))
        
        # Start Button
        self.start_btn = ctk.CTkButton(
            self, 
            text="开始整理 (Sortify)", 
            command=self._on_start_click,
            height=40,
            font=("Roboto", 15, "bold")
        )
        self.start_btn.grid(row=2, column=0, columnspan=2, padx=20, pady=20, sticky="ew")

        # Start disabled until folder selected
        self.start_btn.configure(state="disabled")

    def _on_start_click(self):
        if self.on_start:
            self.on_start()

    def update_progress(self, current: int, total: int, message: str = ""):
        if total > 0:
            progress = current / total
            self.progress_bar.set(progress)
            percentage = int(progress * 100)
            self.status_label.configure(text=f"{message} ({percentage}%)")
        else:
            self.progress_bar.set(0)
            self.status_label.configure(text=message)

    def set_running_state(self, is_running: bool):
        if is_running:
            self.start_btn.configure(state="disabled", text="正在整理...")
            self.progress_bar.configure(progress_color="#1f538d") # Default blue
        else:
            self.start_btn.configure(state="normal", text="开始整理 (Sortify)")
            
    def set_finished_state(self):
        self.start_btn.configure(state="normal", text="完成! 再次整理")
        self.progress_bar.set(1)
        self.status_label.configure(text="整理完成!")

    def enable_start(self):
        self.start_btn.configure(state="normal")
