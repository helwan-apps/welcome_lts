"""Translation support (gettext) with run-time language switching."""
import gettext

from .paths import LOCALE_DIR

# Look in the application folder first, then in the system locale folder.
LOCALE_DIRS = [LOCALE_DIR, "/usr/share/locale"]

DEFAULT_LANGUAGE_CODE = "en_US.UTF-8"


def load_translation(language_code):
    for locale_path in LOCALE_DIRS:
        try:
            translation = gettext.translation(
                "base", localedir=locale_path, languages=[language_code])
            return translation.gettext
        except (FileNotFoundError, OSError):
            continue
    return lambda s: s


_current_gettext = load_translation(DEFAULT_LANGUAGE_CODE)


def set_language(language_code):
    """Switch the active translation. Every `_()` call follows it."""
    global _current_gettext
    _current_gettext = load_translation(language_code)


def _(message):
    """Translate using the currently selected language."""
    return _current_gettext(message)
