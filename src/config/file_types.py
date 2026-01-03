"""
File type definitions for the Filetools application.
"""

# Map of Category Name -> Set of Extensions
FILE_CATEGORIES = {
    "图片": {
        ".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", 
        ".tiff", ".tif", ".ico", ".icon", ".raw", ".heic"
    },
    "文档": {
        ".docx", ".doc", ".pdf", ".txt", ".xlsx", ".xls", 
        ".pptx", ".ppt", ".csv", ".md", ".json", ".xml", 
        ".rtf", ".odt", ".ods", ".odp", ".epub", ".mobi"
    },
    "视频": {
        ".mp4", ".avi", ".mkv", ".mov", ".wmv", ".flv", 
        ".webm", ".m4v", ".mpg", ".mpeg", ".3gp", ".srt", ".ass"
    },
    "音频": {
        ".mp3", ".wav", ".flac", ".aac", ".ogg", ".m4a", 
        ".wma", ".alac", ".aiff"
    },
    "压缩包": {
        ".zip", ".rar", ".7z", ".tar", ".gz", ".bz2", 
        ".xz", ".iso", ".dmg", ".pkg"
    },
    "代码": {
        ".py", ".js", ".html", ".css", ".java", ".cpp", 
        ".c", ".h", ".cs", ".go", ".rs", ".php", ".rb", 
        ".swift", ".kt", ".ts", ".sql", ".sh", ".bat"
    }
}

# Invert the map for O(1) lookups: Extension -> Category
EXTENSION_MAP = {}
for category, extensions in FILE_CATEGORIES.items():
    for ext in extensions:
        EXTENSION_MAP[ext] = category
