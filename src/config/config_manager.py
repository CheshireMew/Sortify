import json
import os
from typing import Dict, Set
from .file_types import FILE_CATEGORIES

class ConfigManager:
    """
    Manages loading and saving of user configuration.
    """
    def __init__(self, config_file: str = "user_config.json"):
        self.config_file = config_file
        self.categories: Dict[str, Set[str]] = self._load_config()

    def _load_config(self) -> Dict[str, Set[str]]:
        """
        Loads config from file or returns defaults. 
        Converts lists in JSON back to sets for internal use.
        """
        if not os.path.exists(self.config_file):
            return FILE_CATEGORIES.copy()
        
        try:
            with open(self.config_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                # Convert lists back to sets
                return {k: set(v) for k, v in data.items()}
        except Exception:
            # Fallback to default if corrupted
            return FILE_CATEGORIES.copy()

    def save_config(self):
        """Saves current configuration to file."""
        # Convert sets to lists for JSON serialization
        data = {k: list(v) for k, v in self.categories.items()}
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=4)
        except IOError as e:
            print(f"Error saving config: {e}")

    def update_category(self, name: str, extensions: Set[str]):
        """Updates or adds a category."""
        self.categories[name] = extensions
        self.save_config()

    def delete_category(self, name: str):
        """Removes a category."""
        if name in self.categories:
            del self.categories[name]
            self.save_config()

    def get_extension_map(self) -> Dict[str, str]:
        """Returns the Extension -> Category mapping."""
        mapping = {}
        for category, extensions in self.categories.items():
            for ext in extensions:
                mapping[ext.lower()] = category
        return mapping
    
    def reset_to_defaults(self):
        """Resets configuration to hardcoded defaults."""
        self.categories = FILE_CATEGORIES.copy()
        self.save_config()
