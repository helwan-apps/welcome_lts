"""The "Welcome" tab and the small widget factories it uses."""
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QCheckBox, QComboBox, QGridLayout, QGroupBox, QHBoxLayout, QLabel,
    QPushButton, QSizePolicy, QSpacerItem, QVBoxLayout,
)

from system_utils import is_live_system

from .i18n import _
from .languages import APP_LANGUAGES, SYSTEM_LANGUAGES
from .themes import THEME_CHOICES

BUTTON_STYLE = "font-size: 13px; padding: 6px 12px;"
COMBO_STYLE = "font-size: 13px; padding: 4px;"


class MainTabMixin:

    # ---------- small factories ----------
    def create_button(self, text, on_click):
        button = QPushButton(text)
        button.clicked.connect(on_click)
        button.setStyleSheet(BUTTON_STYLE)
        return button

    def create_labeled_combobox(self, label_attr, combo_attr, label_text, items, default, on_change=None):
        layout = QHBoxLayout()
        label = QLabel(label_text)
        combo = QComboBox()
        combo.addItems(items)
        index = combo.findText(default)
        if index != -1:
            combo.setCurrentIndex(index)
        if on_change:
            combo.currentTextChanged.connect(on_change)
        combo.setStyleSheet(COMBO_STYLE)
        setattr(self, label_attr, label)
        setattr(self, combo_attr, combo)
        layout.addWidget(label)
        layout.addWidget(combo)
        return layout

    # ---------- the tab ----------
    def create_main_tab(self):
        main_tab_layout = QVBoxLayout(self.main_tab)
        main_tab_layout.setAlignment(Qt.AlignTop)
        main_tab_layout.setSpacing(4)

        if self.logo:
            logo_label = QLabel(self)
            logo_label.setPixmap(self.logo)
            logo_label.setAlignment(Qt.AlignCenter)
            main_tab_layout.addWidget(logo_label)

        self.greeting = QLabel(_(
            "Welcome to the world of Helwan Linux! ❤️\n"
            "We are here to help you build your dreams on the strongest foundation!"))
        self.greeting.setAlignment(Qt.AlignCenter)
        self.greeting.setWordWrap(True)   # never forces the window wider on small screens
        main_tab_layout.addWidget(self.greeting)

        controls = QVBoxLayout()
        controls.setSpacing(4)
        main_tab_layout.addLayout(controls)

        self._build_updates_group(controls)
        if is_live_system():
            self._build_live_buttons(controls)
        self._build_theme_row(controls)

        # Application language
        controls.addLayout(self.create_labeled_combobox(
            label_attr="app_lang_label",
            combo_attr="app_lang_combobox",
            label_text=_("Application Language:"),
            items=list(APP_LANGUAGES.values()),
            default=APP_LANGUAGES.get(self.language_code, "English"),
            on_change=self.change_language,
        ))

        # Startup
        startup_layout = QHBoxLayout()
        self.startup_check = QCheckBox(_("Show on startup"))
        self.startup_check.setChecked(self.show_on_startup)
        self.startup_check.stateChanged.connect(self.update_startup_file)
        startup_layout.addWidget(self.startup_check)
        controls.addLayout(startup_layout)

        self._build_system_language(controls)
        self._build_links(controls)
        self._build_system_info(controls)

        # Spacer: keeps everything at the top
        main_tab_layout.addItem(QSpacerItem(1, 1, QSizePolicy.Minimum, QSizePolicy.Expanding))
        return self.main_tab

    # ---------- sections ----------
    def _build_updates_group(self, controls):
        update_group = QGroupBox(_("System Updates"))
        self.update_group = update_group
        update_layout = QVBoxLayout()

        buttons = QHBoxLayout()
        self.pacman_btn_bottom = self.create_button(
            _("Update System (Pacman)"), lambda: self.run_terminal_cmd("sudo pacman -Syu"))
        buttons.addWidget(self.pacman_btn_bottom)
        self.yay_btn_bottom = self.create_button(
            _("Update System (Yay)"), lambda: self.run_terminal_cmd("yay -Syu"))
        if not self.is_yay_installed():
            self.yay_btn_bottom.setEnabled(False)
            self.yay_btn_bottom.setToolTip(_("Yay is not installed."))
        buttons.addWidget(self.yay_btn_bottom)
        update_layout.addLayout(buttons)

        kernels = QHBoxLayout()
        self.install_linux_btn = self.create_button(_("Install Linux"), self.install_linux_ml)
        kernels.addWidget(self.install_linux_btn)
        self.install_zen_btn = self.create_button(_("Install Linux Zen"), self.install_linux_zen)
        kernels.addWidget(self.install_zen_btn)
        update_layout.addLayout(kernels)

        update_group.setLayout(update_layout)
        controls.addWidget(update_group)

    def _build_live_buttons(self, controls):
        """Installer and partition manager: only on the live ISO."""
        live_layout = QHBoxLayout()
        self.calamares_btn = self.create_button(
            _("Install Helwan Linux"), lambda: self.launch_as_root("calamares"))
        self.gparted_btn = self.create_button(
            _("Partition Manager (GParted)"), lambda: self.launch_as_root("gparted"))
        live_layout.addWidget(self.calamares_btn)
        live_layout.addWidget(self.gparted_btn)
        controls.addLayout(live_layout)

    def _build_theme_row(self, controls):
        theme_layout = QHBoxLayout()
        self.theme_label = QLabel(_("Application Theme:"))
        theme_layout.addWidget(self.theme_label)
        self.theme_combobox = QComboBox()
        self.theme_combobox.addItems(THEME_CHOICES)
        self.theme_combobox.setCurrentText(self.current_theme)
        self.theme_combobox.currentTextChanged.connect(self.save_theme)
        self.theme_combobox.setStyleSheet(COMBO_STYLE)
        theme_layout.addWidget(self.theme_combobox)
        controls.addLayout(theme_layout)

    def _build_system_language(self, controls):
        sys_lang_layout = QHBoxLayout()
        self.sys_lang_label = QLabel(_("System Language:"))
        sys_lang_layout.addWidget(self.sys_lang_label)
        self.system_language_combobox = QComboBox()
        self.system_language_combobox.addItems(list(SYSTEM_LANGUAGES.values()))
        self.system_language_combobox.setStyleSheet(COMBO_STYLE)
        sys_lang_layout.addWidget(self.system_language_combobox)
        controls.addLayout(sys_lang_layout)

        self.apply_lang_btn = self.create_button(_("Apply System Language"), self.apply_system_language)
        controls.addWidget(self.apply_lang_btn)

    def _build_links(self, controls):
        docs_layout = QHBoxLayout()
        self.docs_btn = self.create_button(
            _("Open Documentation"),
            lambda: self.open_url("https://archive.org/compress/helwan-linux-docs.tar"))
        docs_layout.addWidget(self.docs_btn)
        self.youtube_btn = self.create_button(
            _("Open YouTube Channel"),
            lambda: self.open_url("https://www.youtube.com/@HelwanO.S"))
        docs_layout.addWidget(self.youtube_btn)
        controls.addLayout(docs_layout)

    def _build_system_info(self, controls):
        self.system_info_group = QGroupBox(_("System Information"))
        grid = QGridLayout()

        self.disk_space_label = QLabel(_("Available Disk Space:"))
        self.disk_space_status = QLabel()
        self.disk_space_status.setObjectName("disk_space_status")
        grid.addWidget(self.disk_space_label, 0, 0)
        grid.addWidget(self.disk_space_status, 0, 1)

        self.processor_label = QLabel(_("Processor:"))
        self.processor_info = QLabel()
        self.processor_info.setObjectName("system_info")
        self.processor_info.setWordWrap(True)
        grid.addWidget(self.processor_label, 1, 0)
        grid.addWidget(self.processor_info, 1, 1)

        self.memory_label = QLabel(_("RAM:"))
        self.memory_info = QLabel()
        self.memory_info.setObjectName("system_info")
        grid.addWidget(self.memory_label, 2, 0)
        grid.addWidget(self.memory_info, 2, 1)

        self.system_info_group.setLayout(grid)
        controls.addWidget(self.system_info_group)

        buttons = QHBoxLayout()
        self.neofetch_btn = self.create_button(
            _("Show System Info Details"), lambda: self.run_terminal_cmd("helfetch"))
        buttons.addWidget(self.neofetch_btn)
        self.htop_btn = self.create_button(
            _("Performance Monitor"), lambda: self.run_terminal_cmd("htop"))
        buttons.addWidget(self.htop_btn)
        controls.addLayout(buttons)
