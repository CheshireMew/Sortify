import unittest
import os
import shutil
import tempfile
from pathlib import Path
from src.core.file_classifier import FileClassifier
from src.core.file_organizer import FileOrganizer

class TestSortifyCore(unittest.TestCase):
    
    def setUp(self):
        # Create a temporary directory for testing
        self.test_dir = tempfile.mkdtemp()
        self.classifier = FileClassifier()
        self.organizer = FileOrganizer()
        
        # Create dummy files
        self.files = {
            "test.jpg": "图片",
            "doc.pdf": "文档",
            "song.mp3": "音频",
            "unknown.xyz": "其他"
        }
        
        for fname in self.files:
            Path(os.path.join(self.test_dir, fname)).touch()

    def tearDown(self):
        # Remove temporary directory
        shutil.rmtree(self.test_dir)

    def test_classification(self):
        """Test if files are classified correctly."""
        self.assertEqual(self.classifier.classify("image.jpg"), "图片")
        self.assertEqual(self.classifier.classify("doc.pdf"), "文档")
        self.assertEqual(self.classifier.classify("script.py"), "代码")
        self.assertEqual(self.classifier.classify("archive.zip"), "压缩包")
        # Should be None for unknown files
        self.assertIsNone(self.classifier.classify("unknown.file"))

    def test_scan_directory(self):
        """Test if scanner finds correct files."""
        preview = self.organizer.scan_directory(self.test_dir)
        self.assertIn("图片", preview)
        self.assertIn("test.jpg", preview["图片"])
        
        # Unknown files should NOT be in preview
        self.assertNotIn("其他", preview)
        unknown_files = [f for files in preview.values() for f in files if "unknown" in f]
        self.assertEqual(len(unknown_files), 0)

    def test_organization(self):
        """Test actual organization process."""
        stats = self.organizer.organize_files(self.test_dir)
        
        # Check folders exist
        self.assertTrue(os.path.exists(os.path.join(self.test_dir, "图片")))
        
        # Check files moved
        self.assertTrue(os.path.exists(os.path.join(self.test_dir, "图片", "test.jpg")))
        self.assertFalse(os.path.exists(os.path.join(self.test_dir, "test.jpg")))
        
        # Check UNKNOWN files are NOT moved
        self.assertTrue(os.path.exists(os.path.join(self.test_dir, "unknown.xyz")))
        self.assertFalse(os.path.exists(os.path.join(self.test_dir, "其他")))
    
        # Check valid return stats
        self.assertEqual(stats["图片"], 1)

if __name__ == '__main__':
    unittest.main()
