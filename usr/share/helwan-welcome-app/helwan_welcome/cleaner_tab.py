"""The "System Cleaner" tab."""
import subprocess

from PyQt5.QtWidgets import QCheckBox, QGroupBox, QLabel, QMessageBox, QVBoxLayout, QWidget

from .i18n import _


class CleanerTabMixin:

    def create_cleaner_tab(self):
        cleaner_layout = QVBoxLayout(self.cleaner_tab)
        cleaner_group = QGroupBox(_("Pacman Cleaner"))
        cleaner_group.setObjectName("Pacman Cleaner")
        pacman_cleaner_layout = QVBoxLayout()

        self.clean_pacman_cache_full_check = QCheckBox(
            _("Clean Pacman Cache (Full) - Warning! This will remove all downloaded packages."))
        self.clean_pacman_cache_full_check.setObjectName("clean_pacman_cache_full_check")
        pacman_cleaner_layout.addWidget(self.clean_pacman_cache_full_check)

        self.remove_orphan_packages_check = QCheckBox(
            _("Remove Orphan Packages - Packages that are no longer required by any installed package."))
        self.remove_orphan_packages_check.setObjectName("remove_orphan_packages_check")
        pacman_cleaner_layout.addWidget(self.remove_orphan_packages_check)

        self.clean_paccache_keep_two_check = QCheckBox(_("Clean Old Packages (Keep Last 2 Versions)"))
        self.clean_paccache_keep_two_check.setObjectName("clean_paccache_keep_two_check")
        pacman_cleaner_layout.addWidget(self.clean_paccache_keep_two_check)

        self.run_pacman_cleanup_button = self.create_button(_("Run Pacman Cleanup"), self.run_pacman_cleanup)
        self.run_pacman_cleanup_button.setObjectName("run_pacman_cleanup_button")
        pacman_cleaner_layout.addWidget(self.run_pacman_cleanup_button)

        cleaner_group.setLayout(pacman_cleaner_layout)
        cleaner_layout.addWidget(cleaner_group)
        cleaner_layout.addStretch(1)
        return self.cleaner_tab

    def run_pacman_cleanup(self):
        commands = []

        if self.clean_pacman_cache_full_check.isChecked():
            commands.append("sudo pacman -Scc")

        if self.remove_orphan_packages_check.isChecked():
            orphans = subprocess.run(["pacman", "-Qtdq"], stdout=subprocess.PIPE,
                                     stderr=subprocess.DEVNULL, text=True).stdout
            if orphans.strip():
                commands.append("sudo pacman -Rns $(pacman -Qtdq)")

        if self.clean_paccache_keep_two_check.isChecked():
            commands.append("sudo paccache -rk2 --quiet")

        if not commands:
            QMessageBox.information(self, _("Info"), _("No Pacman cleanup options selected."))
            return

        confirmation_text = (_("You are about to run the following commands with root privileges:\n\n")
                             + "\n".join(commands)
                             + _("\n\nAre you sure you want to continue?"))
        reply = QMessageBox.question(self, _("Confirmation"), confirmation_text,
                                     QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        if reply == QMessageBox.Yes:
            self.run_terminal_cmd(" && ".join(commands), _("Running Pacman Cleanup"))
            QMessageBox.information(self, _("Cleanup Done"), _("Pacman cleanup tasks completed."))

    # --- not shown yet (kept for a future "Sync Cleaner" tab) ---
    def create_sync_cleaner_tab(self):
        sync_cleaner_tab = QWidget()
        sync_layout = QVBoxLayout(sync_cleaner_tab)
        sync_layout.addWidget(QLabel(_("Remove Sync Folders")))
        sync_layout.addStretch(1)
        return sync_cleaner_tab

    def remove_sync_folder(self, folder_path):
        title = _("Removing Sync Folder")
        message = _("This action requires administrator privileges to remove the sync folder. "
                    "You might be asked for your password.")
        reply = QMessageBox.warning(self, title, message, QMessageBox.Ok | QMessageBox.Cancel)
        if reply == QMessageBox.Ok:
            self.run_terminal_cmd(["pkexec", "rm", "-rf", "--", folder_path], title)
            QMessageBox.information(self, title, _("Sync folder removal initiated."))
