import PyInstaller.__main__
import customtkinter
import os
import sys

# Get the path to customtkinter module
path_to_ctk = os.path.dirname(customtkinter.__file__)

print(f"CustomTkinter path: {path_to_ctk}")

# Define build arguments
args = [
    'main.py',                       # Entry point
    '--name=Sortify',                # Name of the executable
    '--windowed',                    # Hide the console window
    '--onedir',                      # Create a directory (easier for debugging than --onefile)
    '--noconfirm',                   # Overwrite existing build
    '--clean',                       # Clean cache
    # Add customtkinter data files (essential!)
    '--add-data', f'{path_to_ctk}{os.pathsep}customtkinter/',
    # Add hidden imports if necessary
    '--hidden-import', 'PIL._tkinter_finder',
]

print("Running PyInstaller with arguments:", args)

# Run PyInstaller
PyInstaller.__main__.run(args)

# Post-build: Copy user_config.json if it exists
if os.path.exists('user_config.json'):
    import shutil
    dist_dir = os.path.join('dist', 'Sortify')
    if os.path.exists(dist_dir):
        print(f"Copying user_config.json to {dist_dir}...")
        shutil.copy('user_config.json', os.path.join(dist_dir, 'user_config.json'))
        print("Config copied successfully.")
