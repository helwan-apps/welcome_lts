
Helwan Welcome
This is a version of the Helwan Welcome program for the Helwan Linux distribution.
You can download a copy of the code, modify it, develop it, and communicate to offer your additions to the code.

About Helwan Welcome
Helwan Welcome is a versatile and user-friendly application designed for the Helwan Linux distribution to simplify system management tasks for users of all levels.

Key Features
Update Management
One-click button to update the system using pacman.

One-click button to update AUR packages using yay.

Kernel Installation
Easy installation of the Long-Term Support (LTS) kernel.

Easy installation of the Zen kernel.

Language Support
Change the program interface language among 25 supported languages.

Change the system language with a choice of 25 languages.

System Information
Displays free space available on the root hard disk.

Shows RAM size and processor type.

Quick Access
Direct links to the official documentation page.

Direct links to the Helwan Linux YouTube channel.

System Cleaner
Built-in cleaner for pacman to keep your system optimized and free from unnecessary files.

Directory Structure

```bash
welcome_lts/
├── PKGBUILD
├── usr/
│   ├── local/bin/                       # launcher + first-run script
│   └── share/
│       ├── applications/                # .desktop files
│       ├── hicolor/                     # app icon (16..512 px PNG + scalable SVG)
│       └── helwan-welcome-app/
│           ├── helwan-welcome-app.py    # entry point (thin)
│           ├── helwan_welcome/          # application package
│           │   ├── app.py               # main window, adaptive sizing, scrolling tabs
│           │   ├── main_tab.py          # "Welcome" tab
│           │   ├── cleaner_tab.py       # "System Cleaner" tab
│           │   ├── system_ops.py        # kernels, system language, root launchers, system info
│           │   ├── preferences.py       # settings, theme, language, autostart
│           │   ├── themes.py            # one stylesheet template + a palette per theme
│           │   ├── i18n.py              # gettext with run-time language switching
│           │   ├── languages.py         # supported languages
│           │   └── paths.py
│           ├── services_tab.py         # "System Services" tab
│           ├── helwan_tools.py         # "Trace" tab
│           ├── feedback_tab.py         # "Feedback" tab
│           ├── system_utils.py         # live-system detection
│           ├── sources/                # logo and icon
│           └── locales/                # translations (.po / .mo)
```

Notes
- The window size follows the screen (about 55% x 82%, centered) and every tab scrolls, so it fits small and large displays.
- On the live ISO the installer (Calamares) and GParted are started with `sudo -S -E` (empty password or NOPASSWD): no polkit, works on any desktop.

## 📞 Contact

If you have any suggestions or additions, feel free to contact the development team of Helwan Linux.

## 📄 License

Helwan Welcome is open source and welcomes contributions.
