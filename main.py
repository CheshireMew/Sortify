import os
import sys
import customtkinter as ctk
from src.gui.main_window import MainWindow
from src.utils.logger import setup_logger

def main():
    # Setup Logger
    logger = setup_logger()
    logger.info("Starting Sortify application...")
    
    # Setup UI Theme
    ctk.set_appearance_mode("System")  # Modes: "System" (standard), "Dark", "Light"
    ctk.set_default_color_theme("blue")  # Themes: "blue" (standard), "green", "dark-blue"
    
    # Initialize Window
    app = MainWindow()
    
    # Handle safe exit
    try:
        app.mainloop()
    except Exception as e:
        logger.critical(f"Application crashed: {e}")
        raise

if __name__ == "__main__":
    main()
