"""Application themes. One template, one small palette per theme."""
from string import Template

_TEMPLATE = Template("""
QWidget { background-color: $bg; font-family: 'Segoe UI'; font-size: 14px; color: $fg; }
QLabel { color: $fg; margin-bottom: 5px; }
QPushButton { background-color: $btn_bg; color: $fg; border: 1px solid $btn_border; border-radius: 5px; padding: 7px 12px; margin-top: 3px; margin-bottom: 3px; font-size: 13px; }
QPushButton:hover { background-color: $btn_hover; }
QCheckBox { color: $fg; margin-top: 5px; margin-bottom: 5px; }
QComboBox { background-color: $combo_bg; color: $fg; border: 1px solid $combo_border; border-radius: 3px; padding: 4px; margin-top: 3px; margin-bottom: 3px; font-size: 13px; }
QGroupBox { border: 1px solid $group_border; border-radius: 5px; margin-top: 10px; padding: 10px; color: $fg; }
QGroupBox::title { subcontrol-origin: margin; left: 10px; padding: 0 5px; color: $group_title; }
QLabel#disk_space_status { font-weight: bold; color: $fg; }
QLabel#disk_space_status_ok { color: $ok; }
QLabel#disk_space_status_warning { color: $warn; }
QLabel#disk_space_status_error { color: $err; }
QLabel#system_info { margin-bottom: 2px; color: $fg; }
QTabWidget::pane { border: 1px solid $pane_border; background: $bg; color: $fg; }
QTabWidget::tab-bar QToolButton { background: $btn_bg; color: $fg; border: 1px solid $btn_border; border-radius: 3px; padding: 4px 10px; margin: 2px; font-size: 13px; }
QTabWidget::tab-bar QToolButton:hover { background: $btn_hover; }
QTabWidget::tab-bar QToolButton:selected { background: $btn_hover; font-weight: bold; }
QScrollArea { border: none; }
""")

THEMES = {
    "Default": dict(
        bg="#f5f5f5", fg="#333", btn_bg="#e0e0e0", btn_border="#ccc", btn_hover="#d0d0d0",
        combo_bg="#fff", combo_border="#ccc", group_border="#ccc", group_title="#555",
        ok="green", warn="orange", err="red", pane_border="#C2C7CB", greeting="#555"),
    "Sky Blue": dict(
        bg="#e0f7fa", fg="#212121", btn_bg="#81d4fa", btn_border="#4fc3f7", btn_hover="#4fc3f7",
        combo_bg="#b3e5fc", combo_border="#81d4fa", group_border="#4fc3f7", group_title="#0277bd",
        ok="darkgreen", warn="darkorange", err="darkred", pane_border="#4fc3f7", greeting="#212121"),
    "Light Black": dict(
        bg="#666666", fg="#d0d0d0", btn_bg="#808080", btn_border="#a0a0a0", btn_hover="#a0a0a0",
        combo_bg="#737373", combo_border="#999999", group_border="#999999", group_title="#cccccc",
        ok="lightgreen", warn="yellow", err="red", pane_border="#999999", greeting="#d0d0d0"),
    "Light Purple": dict(
        bg="#e6ccff", fg="#4d194d", btn_bg="#f0d9ff", btn_border="#b388eb", btn_hover="#b388eb",
        combo_bg="#f3e5f5", combo_border="#ce93d8", group_border="#ce93d8", group_title="#8e24aa",
        ok="darkgreen", warn="darkorange", err="darkred", pane_border="#ce93d8", greeting="#4d194d"),
    "Light Black (Faded)": dict(
        bg="#505050", fg="#e0e0e0", btn_bg="#707070", btn_border="#909090", btn_hover="#909090",
        combo_bg="#606060", combo_border="#808080", group_border="#808080", group_title="#c0c0c0",
        ok="lightgreen", warn="yellow", err="red", pane_border="#808080", greeting="#e0e0e0"),
}

# Themes offered in the theme selector, in display order.
THEME_CHOICES = ["Default", "Sky Blue", "Light Black", "Light Purple"]


def build_stylesheet(theme_name):
    """Return the Qt stylesheet for a theme, or None if the theme is unknown."""
    palette = THEMES.get(theme_name)
    return _TEMPLATE.substitute(palette) if palette else None


def greeting_style(theme_name):
    palette = THEMES.get(theme_name)
    if not palette:
        return None
    return ("font-size: 17px; margin-top: 10px; margin-bottom: 15px; "
            "color: %s;" % palette["greeting"])
