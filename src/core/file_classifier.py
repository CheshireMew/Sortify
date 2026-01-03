import os
from pathlib import Path
from typing import Optional
from ..config.file_types import EXTENSION_MAP

class FileClassifier:
    """
    Responsible for classifying files based on their extensions using the defined configuration.
    """
    
    def __init__(self, config_manager=None):
        # Determine extension map source
        if config_manager:
            self.extension_map = config_manager.get_extension_map()
        else:
            # Fallback (mostly for old tests/scripts)
            from ..config.file_types import EXTENSION_MAP
            self.extension_map = EXTENSION_MAP

    def refresh_rules(self, config_manager):
        """Updates rules from config manager."""
        self.extension_map = config_manager.get_extension_map()

    def classify(self, file_path: str) -> Optional[str]:
        """
        Determines the category of a file based on its extension.
        
        Args:
            file_path: The absolute path or filename of the file.
            
        Returns:
            str: The category name, or None if unknown/ignored.
        """
        _, ext = os.path.splitext(file_path)
        ext = ext.lower()
        
        return self.extension_map.get(ext, None)

    @staticmethod
    def get_extension(file_path: str) -> str:
        """Helper to safely get lowercase extension."""
        _, ext = os.path.splitext(file_path)
        return ext.lower()
