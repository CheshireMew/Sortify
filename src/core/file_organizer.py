import os
import shutil
from pathlib import Path
from typing import Dict, List, Tuple
from .file_classifier import FileClassifier
from ..utils.logger import setup_logger
from ..config.config_manager import ConfigManager

logger = setup_logger("Sortify_Core")

class FileOrganizer:
    """
    Handles the actual scanning and organization of files.
    """
    
    def __init__(self, config_manager: ConfigManager = None):
        self.config_manager = config_manager if config_manager else ConfigManager()
        self.classifier = FileClassifier(self.config_manager)

    def reload_config(self):
        """Reloads configuration."""
        self.classifier.refresh_rules(self.config_manager)

    def scan_directory(self, source_dir: str) -> Dict[str, List[str]]:
        """
        Scans the directory and groups files by category without moving them.
        Used for the preview feature.
        
        Args:
            source_dir: The directory to scan.
            
        Returns:
            Dict[str, List[str]]: A dictionary mapping Category -> List of filenames.
        """
        if not os.path.exists(source_dir):
            logger.error(f"Directory not found: {source_dir}")
            return {}

        preview_data = {}
        
        # Only scan files in the root directory (ignore subfolders)
        try:
            with os.scandir(source_dir) as entries:
                for entry in entries:
                    if entry.is_file():
                        category = self.classifier.classify(entry.name)
                        
                        # Skip if category is None (Ignored file)
                        if category is None:
                            continue

                        if category not in preview_data:
                            preview_data[category] = []
                        preview_data[category].append(entry.name)
        except PermissionError as e:
            logger.error(f"Permission denied accessing {source_dir}: {e}")
            
        return preview_data

    def organize_files(self, source_dir: str, callback=None) -> Dict[str, int]:
        """
        Executes the file organization.
        
        Args:
            source_dir: The directory to organize.
            callback: Optional function to call with progress updates (current, total, message).
            
        Returns:
            Dict[str, int]: Statistics of moved files per category.
        """
        if not os.path.exists(source_dir):
            return {}

        stats = {}
        preview_data = self.scan_directory(source_dir)
        
        # Calculate total files for progress bar
        total_files = sum(len(files) for files in preview_data.values())
        processed_count = 0
        
        logger.info(f"Starting organization of {source_dir}. Total files: {total_files}")

        for category, files in preview_data.items():
            # Create category directory
            target_dir = os.path.join(source_dir, category)
            if not os.path.exists(target_dir):
                try:
                    os.makedirs(target_dir)
                    logger.info(f"Created directory: {target_dir}")
                except OSError as e:
                    logger.error(f"Failed to create directory {target_dir}: {e}")
                    continue

            moved_count = 0
            for filename in files:
                source_path = os.path.join(source_dir, filename)
                
                # Determine destination path
                dest_path = self._get_unique_path(target_dir, filename)
                
                try:
                    # Move the file
                    shutil.move(source_path, dest_path)
                    moved_count += 1
                    logger.info(f"Moved: {filename} -> {category}/")
                except Exception as e:
                    logger.error(f"Failed to move {filename}: {e}")
                
                # Update progress
                processed_count += 1
                if callback:
                    callback(processed_count, total_files, f"Processing: {filename}")
            
            stats[category] = moved_count

        logger.info("Organization completed.")
        return stats

    def _get_unique_path(self, target_dir: str, filename: str) -> str:
        """
        Generates a unique file path to avoid overwriting existing files.
        If file exists, appends _1, _2, etc.
        """
        name, ext = os.path.splitext(filename)
        dest_path = os.path.join(target_dir, filename)
        
        counter = 1
        while os.path.exists(dest_path):
            new_filename = f"{name}_{counter}{ext}"
            dest_path = os.path.join(target_dir, new_filename)
            counter += 1
            
        return dest_path
