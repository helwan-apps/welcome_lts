"""Settings, theme, language and startup behaviour of the main window."""
import os
import sys

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QIcon, QPixmap
from PyQt5.QtWidgets import (
    QApplication, QCheckBox, QGroupBox, QMessageBox, QPushButton, QTextEdit,
)

from . import i18n
from .i18n import _
from .languages import APP_LANGUAGES, RTL_LANGUAGES
from .paths import ENTRY_SCRIPT, ICON_FILE, ICON_NAME, LOGO_FILE
from .themes import build_stylesheet, greeting_style


class PreferencesMixin:

    # ---------- icon / logo ----------
    def load_app_icon(self):
        """Themed icon when installed, bundled file otherwise."""
        return QIcon.fromTheme(ICON_NAME, QIcon(ICON_FILE))

    def load_logo(self):
        if os.path.exists(LOGO_FILE):
            logo = QPixmap(LOGO_FILE)
            return logo.scaledToWidth(150, Qt.SmoothTransformation) if not logo.isNull() else None
        print(f"Warning: Logo not found at {LOGO_FILE}")
        return None

    # ---------- saved settings ----------
    def load_settings(self):
        # Restore the saved language
        if self.app_lang_combobox:
            saved_language_index = self.settings.value("language_index", 0, type=int)
            self._loading_settings = True
            try:
                self.app_lang_combobox.setCurrentIndex(saved_language_index)
                self.change_language(self.app_lang_combobox.currentText())
            finally:
                self._loading_settings = False

        # Restore the saved theme
        if self.theme_combobox:
            saved_theme = self.settings.value("theme", "Default", type=str)
            index = self.theme_combobox.findText(saved_theme)
            if index != -1:
                self.theme_combobox.setCurrentIndex(index)
                self.load_theme(saved_theme)

    # ---------- theme ----------
    def load_theme(self, theme_name):
        stylesheet = build_stylesheet(theme_name)
        if stylesheet is None:
            return
        self.setStyleSheet(stylesheet)
        if self.greeting:
            self.greeting.setStyleSheet(greeting_style(theme_name))

    def save_theme(self, theme_name):
        self.current_theme = theme_name
        self.load_theme(theme_name)
        self.settings.setValue("theme", theme_name)

    # ---------- autostart ----------
    @staticmethod
    def _autostart_file():
        return os.path.join(os.path.expanduser("~/.config/autostart"), "helwan_welcome.desktop")

    def check_startup_enabled(self):
        return os.path.exists(self._autostart_file())

    def update_startup_file(self, state):
        startup_file_path = self._autostart_file()
        if state == Qt.Checked:
            os.makedirs(os.path.dirname(startup_file_path), exist_ok=True)
            icon = ICON_NAME if QIcon.hasThemeIcon(ICON_NAME) else ICON_FILE
            with open(startup_file_path, "w") as f:
                f.write("[Desktop Entry]\n")
                f.write("Type=Application\n")
                f.write(f"Exec={sys.executable} {ENTRY_SCRIPT}\n")
                f.write("Hidden=false\n")
                f.write("X-GNOME-Autostart-enabled=true\n")
                f.write("Name=Helwan Welcome\n")
                f.write("Comment=Welcome application for Helwan Linux\n")
                f.write(f"Icon={icon}\n")
        elif os.path.exists(startup_file_path):
            os.remove(startup_file_path)
        self.show_on_startup = state == Qt.Checked

    # ---------- language ----------
    def change_language(self, language_name):
        for code, name in APP_LANGUAGES.items():
            if name != language_name:
                continue
            if code == getattr(self, "language_code", None):
                return  # same language, nothing to do

            i18n.set_language(code)
            self.language_code = code
            QApplication.setLayoutDirection(Qt.RightToLeft if code in RTL_LANGUAGES else Qt.LeftToRight)
            self.retranslate_ui()
            self.rebuild_dynamic_tabs()
            self.settings.setValue("language_index", self.app_lang_combobox.currentIndex())
            self.settings.sync()

            # Tell the user once, only for a real change (not while loading settings)
            if not getattr(self, "_loading_settings", False):
                QMessageBox.information(
                    self, _("Language Changed"),
                    _("Application language has been changed. Some changes may require an application restart."))
            return
        print(f"Warning: Language code not found for {language_name}")

    def dynamic_tab_builders(self):
        """Tabs built in external files: (translated title, builder) in order."""
        from services_tab import create_services_tab
        from feedback_tab import create_feedback_tab
        from helwan_tools import helwan_tools
        return [
            (_("System Services"), lambda: create_services_tab(self, self.run_terminal_cmd, _)),
            (_("Trace"), lambda: helwan_tools(self, _)),
            (_("Feedback"), lambda: create_feedback_tab(self, _)),
        ]

    def rebuild_dynamic_tabs(self):
        """Rebuild the external tabs after a language change so their text is translated."""
        current = self.tabs.currentIndex()
        for index, (title, builder) in enumerate(self.dynamic_tab_builders(), start=2):
            if index >= self.tabs.count():
                break
            old_widget = self.tabs.widget(index)
            # Keep whatever the user typed in the feedback tab
            saved_text = ""
            if old_widget is not None:
                text_edit = old_widget.findChild(QTextEdit)
                if text_edit is not None:
                    saved_text = text_edit.toPlainText()
            self.tabs.removeTab(index)
            if old_widget is not None:
                old_widget.deleteLater()
            new_widget = builder()
            if saved_text:
                new_text_edit = new_widget.findChild(QTextEdit)
                if new_text_edit is not None:
                    new_text_edit.setPlainText(saved_text)
            self.tabs.insertTab(index, self.wrap_scroll(new_widget), title)
        self.tabs.setCurrentIndex(current)

    def retranslate_ui(self):
        self.setWindowTitle(_("Welcome to Helwan Linux"))
        self.tabs.setTabText(0, _("Welcome"))
        self.tabs.setTabText(1, _("System Cleaner"))
        for index, (title, _builder) in enumerate(self.dynamic_tab_builders(), start=2):
            if index < self.tabs.count():
                self.tabs.setTabText(index, title)

        # (attribute name, translated text) for every simple widget
        simple = [
            ("calamares_btn", _("Install Helwan Linux")),
            ("gparted_btn", _("Partition Manager (GParted)")),
            ("app_lang_label", _("Application Language:")),
            ("startup_check", _("Show on startup")),
            ("pacman_btn_bottom", _("Update System (Pacman)")),
            ("yay_btn_bottom", _("Update System (Yay)")),
            ("install_linux_btn", _("Install Linux")),
            ("install_zen_btn", _("Install Linux Zen")),
            ("sys_lang_label", _("System Language:")),
            ("apply_lang_btn", _("Apply System Language")),
            ("docs_btn", _("Open Documentation")),
            ("youtube_btn", _("Open YouTube Channel")),
            ("disk_space_label", _("Available Disk Space:")),
            ("processor_label", _("Processor:")),
            ("memory_label", _("RAM:")),
            ("neofetch_btn", _("Show System Info Details")),
            ("htop_btn", _("Performance Monitor")),
            ("theme_label", _("Application Theme:")),
        ]
        for attr, text in simple:
            widget = getattr(self, attr, None)
            if widget:
                widget.setText(text)

        for attr, text in (("update_group", _("System Updates")),
                           ("system_info_group", _("System Information"))):
            group = getattr(self, attr, None)
            if group:
                group.setTitle(text)

        if getattr(self, "yay_btn_bottom", None):
            self.yay_btn_bottom.setToolTip(
                "" if self.is_yay_installed() else _("Yay is not installed."))

        if self.greeting:
            self.greeting.setText(_(
                "Welcome to the world of Helwan Linux! ❤️\n"
                "We are here to help you build your dreams on the strongest foundation!"))

        cleaner_group = self.findChild(QGroupBox, "Pacman Cleaner")
        if cleaner_group:
            cleaner_group.setTitle(_("Pacman Cleaner"))
            for name, text in (
                ("clean_pacman_cache_full_check",
                 _("Clean Pacman Cache (Full) - Warning! This will remove all downloaded packages.")),
                ("remove_orphan_packages_check",
                 _("Remove Orphan Packages - Packages that are no longer required by any installed package.")),
                ("clean_paccache_keep_two_check", _("Clean Old Packages (Keep Last 2 Versions)")),
                ("clean_paccache_uninstalled_check", _("Remove Uninstalled Packages from Cache")),
            ):
                check = self.findChild(QCheckBox, name)
                if check:
                    check.setText(text)
            run_button = self.findChild(QPushButton, "run_pacman_cleanup_button")
            if run_button:
                run_button.setText(_("Run Pacman Cleanup"))
