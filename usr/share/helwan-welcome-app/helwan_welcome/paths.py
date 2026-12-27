"""Filesystem locations used by the application."""
import os

# .../helwan-welcome-app (the folder that holds the entry script)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ENTRY_SCRIPT = os.path.join(BASE_DIR, "helwan-welcome-app.py")
LOCALE_DIR = os.path.join(BASE_DIR, "locales")
LOGO_FILE = os.path.join(BASE_DIR, "sources", "logo.png")
ICON_FILE = os.path.join(BASE_DIR, "sources", "helwan-icon.png")

# Name of the themed icon installed by the package (hicolor theme)
ICON_NAME = "helwan-welcome"
