# Implementation Plan - Settings & Customization

The goal is to allow users to customize file sorting rules and ensure unclassified files remain untouched.

## User Review Required
> [!IMPORTANT]
> **Logic Change**: Files that do not match any configured category will now be **ignored** (left in the source folder) instead of being moved to an "其他" (Other) folder.

## Proposed Changes

### Configuration Layer
#### [NEW] [config_manager.py](file:///e:/Work/Code/Filetools/src/config/config_manager.py)
- Create a `ConfigManager` class.
- Responsibilities:
    - Load rules from `user_config.json`.
    - Fallback to defaults in `file_types.py` if no config exists.
    - Save updated rules to `user_config.json`.
    - Provide access to the current mapping.

### Core Logic
#### [MODIFY] [file_classifier.py](file:///e:/Work/Code/Filetools/src/core/file_classifier.py)
- Update `__init__` to accept `ConfigManager`.
- **Critical Change**: Return `None` instead of `"其他"` when no match is found.
- Support reloading rules.

#### [MODIFY] [file_organizer.py](file:///e:/Work/Code/Filetools/src/core/file_organizer.py)
- Update loop to skip file if `classifier.classify()` returns `None`.
- Log skipped files as "Ignored".

### UI Layer
#### [NEW] [settings_window.py](file:///e:/Work/Code/Filetools/src/gui/settings_window.py)
- Create a `SettingsWindow` (CTkToplevel).
- Features:
    - List of Categories (Sidebar or Tabs).
    - Text Area or ListBox to edit extensions for selected category.
    - "Save" and "Reset to Default" buttons.
    - Ability to add new Categories.

#### [MODIFY] [main_window.py](file:///e:/Work/Code/Filetools/src/gui/main_window.py)
- Add "⚙️ 设置" (Settings) button to the top-right or Control Panel.
- Pass `ConfigManager` instance down to components.

## Verification Plan

### Automated Tests
- `test_config_manager`: Test load/save/reset.
- `test_classifier_loading`: Test that new rules apply immediately.
- `test_organizer_skip`: Verify unlisted files are NOT moved.

### Manual Verification
1. Run app.
2. Verify "Other" files (like .exe) are not moved in Preview or Execution.
3. Open Settings.
4. Add `.exe` to "可执行程序" category.
5. Save.
6. Verify .exe files are now categorized.
