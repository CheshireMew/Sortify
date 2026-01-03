import customtkinter as ctk
from typing import Dict, List

class PreviewPanel(ctk.CTkFrame):
    """
    Component for displaying file scan results and statistics.
    """
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)
        
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        
        # Title
        self.title_label = ctk.CTkLabel(
            self, 
            text="整理预览:", 
            font=("Roboto", 16, "bold"),
            anchor="w"
        )
        self.title_label.grid(row=0, column=0, padx=10, pady=10, sticky="ew")
        
        # Scrollable Frame for listing categories
        self.content_frame = ctk.CTkScrollableFrame(self, label_text="文件统计")
        self.content_frame.grid(row=1, column=0, padx=10, pady=(0, 10), sticky="nsew")
        self.content_frame.grid_columnconfigure(1, weight=1)
        
        # Placeholder text
        self.placeholder_label = ctk.CTkLabel(
            self.content_frame, 
            text="请先选择文件夹以查看预览",
            text_color="gray"
        )
        self.placeholder_label.pack(pady=20)
        
        self.category_rows = []

    def update_preview(self, data: Dict[str, List[str]]):
        """
        Updates the UI with scan data.
        
        Args:
            data: Dict mapping Category -> List of filenames
        """
        # Clear existing
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        self.category_rows = []
        
        if not data:
            self.placeholder_label = ctk.CTkLabel(
                self.content_frame, 
                text="文件夹为空或没有可整理文件",
                text_color="gray"
            )
            self.placeholder_label.pack(pady=20)
            return

        total_files = sum(len(files) for files in data.values())
        
        # Header stats
        self.title_label.configure(text=f"整理预览 (共发现 {total_files} 个文件):")
        
        # Create a row for each category
        row_idx = 0
        for category, files in sorted(data.items(), key=lambda x: len(x[1]), reverse=True):
            count = len(files)
            
            # Icon/Category Label
            cat_label = ctk.CTkLabel(
                self.content_frame, 
                text=f"📂 {category}", 
                font=("Roboto", 14),
                anchor="w"
            )
            cat_label.grid(row=row_idx, column=0, padx=10, pady=5, sticky="w")
            
            # File count + details
            details = ", ".join(files[:3])
            if count > 3:
                details += f" ... 等{count}个文件"
                
            info_label = ctk.CTkLabel(
                self.content_frame, 
                text=f"{count} 个文件 ({details})",
                text_color="gray",
                anchor="w"
            )
            info_label.grid(row=row_idx, column=1, padx=10, pady=5, sticky="ew")
            
            row_idx += 1
