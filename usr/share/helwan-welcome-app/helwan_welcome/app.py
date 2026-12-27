"""Main window of Helwan Welcome."""
import sys

from PyQt5.QtCore import QSettings, Qt, QTimer
from PyQt5.QtWidgets import (
    QApplication, QFrame, QScrollArea, QTabWidget, QVBoxLayout, QWidget,
)

from .cleaner_tab import CleanerTabMixin
from .i18n import DEFAULT_LANGUAGE_CODE, _
from .main_tab import MainTabMixin
from .preferences import PreferencesMixin
from .system_ops import SystemOpsMixin


class WelcomeApp(PreferencesMixin, MainTabMixin, CleanerTabMixin, SystemOpsMixin, QWidget):

    def __init__(self):
        super().__init__()
        self.language_code = DEFAULT_LANGUAGE_CODE
        self.show_on_startup = self.check_startup_enabled()
        self.current_theme = "Default"

        self.settings = QSettings("Helwan", "WelcomeApp")
        self.logo = self.load_logo()
        self.greeting = None

        # Widgets created later by the tabs (kept as None until then)
        self.app_lang_label = None
        self.app_lang_combobox = None
        self.startup_check = None
        self.theme_label = None
        self.theme_combobox = None
        self.system_info_group = None

        self.tabs = QTabWidget()
        self.main_tab = QWidget()
        self.cleaner_tab = QWidget()

        self.init_ui()
        self.load_theme(self.current_theme)   # theme needs the widgets to exist
        self.load_settings()                  # saved settings need them too

        self.check_disk_space()
        self.update_system_info()

        self.timer = QTimer()
        self.timer.timeout.connect(self.check_disk_space)
        self.timer.start(5000)

    # ---------- layout ----------
    @staticmethod
    def wrap_scroll(widget):
        """Put a tab inside a scroll area so nothing is cut off on small screens."""
        area = QScrollArea()
        area.setWidgetResizable(True)
        area.setFrameShape(QFrame.NoFrame)
        area.setWidget(widget)
        return area

    def init_ui(self):
        main_layout = QVBoxLayout(self)

        self.tabs.addTab(self.wrap_scroll(self.create_main_tab()), _("Welcome"))
        self.tabs.addTab(self.wrap_scroll(self.create_cleaner_tab()), _("System Cleaner"))
        # Tabs built in other files (Services / Trace / Feedback)
        for title, builder in self.dynamic_tab_builders():
            self.tabs.addTab(self.wrap_scroll(builder()), title)

        main_layout.addWidget(self.tabs)
        self.setLayout(main_layout)

        self.setWindowTitle(_("Welcome to Helwan Linux"))
        self.setWindowIcon(self.load_app_icon())
        self.apply_adaptive_size()

        self.load_settings()

    def apply_adaptive_size(self):
        """Size the window from the screen it opens on, so it fits every display."""
        screen = QApplication.primaryScreen()
        if screen is None:
            self.resize(820, 700)
            return
        avail = screen.availableGeometry()

        width = min(max(int(avail.width() * 0.55), 780), 1000)
        height = min(max(int(avail.height() * 0.82), 640), 920)
        # never bigger than the screen itself
        width = min(width, int(avail.width() * 0.96))
        height = min(height, int(avail.height() * 0.96))

        self.setMinimumSize(min(560, int(avail.width() * 0.9)), min(440, int(avail.height() * 0.9)))
        self.resize(width, height)
        self.move(avail.x() + (avail.width() - width) // 2,
                  avail.y() + (avail.height() - height) // 2)


def main():
    # Crisp rendering and correct sizes on HiDPI screens (must be set before QApplication)
    QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)
    QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps, True)

    app = QApplication(sys.argv)
    if hasattr(app, "setDesktopFileName"):
        app.setDesktopFileName("helwan-welcome-app")   # lets the shell match the window to its icon
    window = WelcomeApp()
    window.show()
    sys.exit(app.exec_())
