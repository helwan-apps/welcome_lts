"""System actions: terminal commands, root launchers, kernels, locale, system info."""
import platform
import shlex
import shutil
import subprocess
import tempfile
import webbrowser

import psutil
from PyQt5.QtCore import QTimer
from PyQt5.QtWidgets import QMessageBox

from .i18n import _
from .languages import SYSTEM_LANGUAGES

# Shown after a kernel install; only touches GRUB when GRUB is really there.
_GRUB_UPDATE = (
    'if [ -d /boot/grub ]; then '
    'grub-mkconfig -o /boot/grub/grub.cfg && '
    'echo "GRUB updated. {kernel} is now available in the boot menu."; '
    'else echo "GRUB was not found: please update your bootloader entries manually."; fi'
)

KERNEL_SCRIPTS = {
    "linux": (
        "set -e\n"
        "pacman -S linux linux-headers\n"
        "mkinitcpio -P\n" + _GRUB_UPDATE.format(kernel="Linux kernel")
    ),
    "linux-zen": (
        "set -e\n"
        "pacman -S --needed linux-zen linux-zen-headers\n" + _GRUB_UPDATE.format(kernel="Linux Zen")
    ),
}

# Runs as root with the locale and the "LANG=..." value passed as arguments ($1, $2),
# so no user-controlled text is ever parsed as shell code.
LOCALE_SCRIPT = (
    'sed -i "s/^#\\s*$1/$1/" /etc/locale.gen && '
    'locale-gen && '
    'localectl set-locale "LANG=$2"'
)


class SystemOpsMixin:

    # ---------- helpers ----------
    def open_url(self, url):
        webbrowser.open(url)

    def run_terminal_cmd(self, command, title=None):
        """Run a command in helwan-terminal. `command` is a string or an argument list."""
        if title is None:
            title = _("Running Command")
        if not isinstance(command, str):
            command = shlex.join(command)
        inner = f"{command}; echo; echo Press Enter to exit...; read"
        try:
            subprocess.Popen([
                "helwan-terminal",
                "--hold",
                "--title", title,
                "--command",
                f"bash -ic {shlex.quote(inner)}",
            ])
        except FileNotFoundError:
            QMessageBox.critical(self, _("Error"),
                                 _("helwan-terminal is not installed. Please install helwan-terminal."))

    def launch_as_root(self, program):
        """Start a graphical program as root with sudo (any desktop, no polkit).

        The live user has no password: `sudo -S` gets an empty line, so it works
        both with NOPASSWD and with an empty password, and never hangs waiting.
        """
        # A file, not a pipe: Calamares logs a lot and a full pipe would freeze it.
        log = tempfile.TemporaryFile(mode="w+", errors="replace")
        try:
            proc = subprocess.Popen(["sudo", "-S", "-p", "", "-E", program],
                                    stdin=subprocess.PIPE, stdout=subprocess.DEVNULL,
                                    stderr=log, text=True)
        except OSError as e:
            log.close()
            QMessageBox.critical(self, _("Error"), str(e))
            return

        try:
            proc.stdin.write("\n")
            proc.stdin.close()
        except BrokenPipeError:
            pass  # sudo already exited; check() reports why

        def check():
            if proc.poll() not in (None, 0):
                log.seek(0)
                message = log.read()[-2000:].strip()
                QMessageBox.critical(self, _("Error"),
                                     message or f"{program}: exit code {proc.returncode}")

        QTimer.singleShot(3000, check)

    def is_yay_installed(self):
        try:
            process = subprocess.run(["yay", "--version"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            return process.returncode == 0
        except FileNotFoundError:
            return False

    # ---------- kernels ----------
    def install_linux_ml(self):
        self.run_terminal_cmd(["pkexec", "bash", "-c", KERNEL_SCRIPTS["linux"]],
                              _("Installing Linux Kernel"))

    def install_linux_zen(self):
        self.run_terminal_cmd(["pkexec", "bash", "-c", KERNEL_SCRIPTS["linux-zen"]],
                              _("Installing Linux Zen Kernel"))

    # ---------- system language ----------
    def apply_system_language(self):
        selected_lang_name = self.system_language_combobox.currentText()
        lang_code = next((code for code, name in SYSTEM_LANGUAGES.items()
                          if name == selected_lang_name), None)
        if not lang_code:
            QMessageBox.critical(self, _("Error"), _("Please select a valid system language."))
            return

        base_lang_code = lang_code.replace(".UTF-8", "")  # avoid doubling the suffix

        # Is this language already active?
        try:
            current_locale_output = subprocess.check_output(["localectl", "status"]).decode()
            if f"LANG={base_lang_code}.UTF-8" in current_locale_output:
                QMessageBox.information(self, _("No Change Needed"),
                                        _("The selected language is already active."))
                return
        except Exception as e:
            QMessageBox.warning(self, _("Warning"),
                                _("Could not verify current system language:\n") + str(e))

        cmd = ["pkexec", "bash", "-c", LOCALE_SCRIPT, "bash",
               f"{base_lang_code}.UTF-8 UTF-8", f"{base_lang_code}.UTF-8"]
        try:
            process = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            if process.returncode == 0:
                QMessageBox.information(
                    self, _("Success"),
                    _("System language changed successfully. Please restart your system to apply changes."))
            else:
                QMessageBox.critical(self, _("Error"),
                                     _("Failed to apply system language:\n") + process.stderr.decode().strip())
        except FileNotFoundError:
            QMessageBox.critical(
                self, _("Error"),
                _("Required system tools not found. Please ensure 'pkexec', 'sed', and 'locale-gen' are installed."))
        except Exception as e:
            QMessageBox.critical(self, _("Error"), _("An unexpected error occurred:\n") + str(e))

    # ---------- live system info ----------
    def check_disk_space(self):
        try:
            total, used, free = shutil.disk_usage("/")
            free_gb = free // (2 ** 30)
            warning_threshold = 10  # GB
            error_threshold = 5     # GB

            self.disk_space_status.setText(f"{free_gb} GB {_('Free')}")
            if free_gb < error_threshold:
                color = "red"
            elif free_gb < warning_threshold:
                color = "orange"
            else:
                color = "green"
            self.disk_space_status.setStyleSheet(f"font-weight: bold; color: {color};")
        except Exception as e:
            print(f"Error checking disk space: {e}")
            self.disk_space_status.setText(_("N/A"))

    def update_system_info(self):
        processor_info = None
        if platform.system() == "Linux":
            try:
                with open("/proc/cpuinfo", "r") as f:
                    for line in f:
                        if "model name" in line:
                            processor_info = line.split(":")[1].strip()
                            break
            except FileNotFoundError:
                print("Error: /proc/cpuinfo not found.")
            except Exception as e:
                print(f"Error reading /proc/cpuinfo: {e}")

        if not processor_info:
            processor_info = platform.processor() or _("N/A")
        self.processor_info.setText(processor_info)

        try:
            total_memory_gb = round(psutil.virtual_memory().total / (1024 ** 3), 2)
            self.memory_info.setText(f"{total_memory_gb} GB")
        except Exception as e:
            print(f"Error getting memory info: {e}")
            self.memory_info.setText(_("N/A"))
