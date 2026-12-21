# Helwan Welcome

**Helwan Welcome** is the welcome and system-assistance application developed for **Helwan Linux**. It provides a central place to access common setup tasks, system maintenance controls, diagnostic utilities, and project support links.

The application is written in Python and uses **PyQt5** for its graphical interface. It is designed for Helwan Linux and its Arch Linux-based environment.

## Features

### Welcome and system overview

- Displays available space on the root filesystem.
- Shows processor and memory information.
- Provides quick access to Helwan Linux documentation and the official YouTube channel.
- Offers launch buttons for `helfetch` and `htop`.
- Allows the user to choose the application theme.
- Allows the user to select the application interface language.
- Includes an option to launch Welcome automatically at login.

### Live-session tools

When the application detects an Archiso live session, it displays shortcuts for:

- **Install Helwan Linux** — launches Calamares.
- **Partition Manager** — launches GParted.

These tools can make changes to storage devices when their respective operations are carried out. Review the selected disk and partitioning plan carefully before applying changes.

### System updates and kernel options

- Runs a system update through Pacman (`pacman -Syu`).
- Offers an AUR update through Yay when Yay is installed.
- Provides an option to install the standard Linux kernel and headers.
- Provides an option to install the Linux Zen kernel and headers.

Kernel installation also runs the related initramfs and bootloader update commands defined by the application.

### System Cleaner

The Pacman cleaner provides selectable maintenance operations:

- Clear the complete Pacman package cache.
- Remove orphaned packages.
- Remove older cached package versions while keeping the latest two versions.

The application displays a confirmation prompt before running the selected cleanup commands. Cache cleanup and package removal can affect the ability to downgrade or reinstall packages, so review the selected operations before confirming.

### System Services and quick fixes

The System Services tab provides controls to:

- Restart NetworkManager.
- Enable or disable the Bluetooth service.

It also provides quick-fix actions to:

- Rebuild the initramfs for the `linux-lts` kernel preset.
- Regenerate the GRUB configuration.
- Check installed package files with `pacman -Qkk`.

Actions that require elevated privileges use the system's privilege-authentication mechanism.

### Diagnostics and Helwan tools

The diagnostics tab provides launch shortcuts for the following Helwan utilities:

- `momo` — System Doctor.
- `hel-process` — Process Manager.
- `hel-bootfix` — boot troubleshooting utility.
- `hel-netfix` — network and package update troubleshooting utility.

These utilities are separate programs and must be installed on the system to be available.

### Feedback

Users can submit feedback by choosing a category:

- General Critique
- Feature Request
- Performance Issue
- Bug Report

Feedback can be prepared for submission through the Helwan Linux GitHub issue tracker or by email. A web browser or mail handler is required for the selected method.

### Localization

The interface includes gettext-based translations and supports right-to-left layout for configured RTL languages. Translation source files (`.po`) and compiled catalogs (`.mo`) are stored in the application's locale directories.

## Requirements

The package declares the following dependencies:

- Python
- PyQt5
- psutil for Python
- gettext
- libwnck3
- arandr

Some features call external system utilities or optional Helwan applications. Depending on the selected feature, these include:

- `pacman`, `yay`, and `paccache`
- `pkexec` and PolicyKit authentication support
- `systemctl`, `mkinitcpio`, `grub-mkconfig`, and `localectl`
- `calamares` and `gparted` (live-session shortcuts)
- `helwan-terminal`, `helfetch`, `htop`, `momo`, `hel-process`, `hel-bootfix`, and `hel-netfix`

Optional tools are not all package dependencies of `welcome_lts`; install the tools required by the features you intend to use.

## Installation

### Build and install on Helwan Linux / Arch Linux

Clone the repository:

```bash
git clone https://github.com/helwan-linux/welcome_lts.git
cd welcome_lts
```

Build the package:

```bash
makepkg -si
```

`makepkg` installs the package dependencies and builds the package. Review the PKGBUILD before building if you are changing the package or installing it on a system other than Helwan Linux.

## Running

After installation, launch the application from the desktop applications menu, or run:

```bash
helwan-welcome-app
```

The package also installs the `welcome_lts` command as an alias for the application launcher:

```bash
welcome_lts
```

## Automatic startup

The package installs a first-run launcher through XDG autostart.

- **Live session:** Welcome is launched at each live login. The live session is detected through `/run/archiso` or the `archiso` kernel command-line marker.
- **Installed system:** Welcome is launched once for each user account. The completion state is stored in that user's application settings.
- **Manual launch:** The application remains available from the applications menu or command line.

The Welcome interface also includes a **Show on startup** option for managing its own per-user autostart entry.

## Project layout

```text
welcome_lts/
├── PKGBUILD
├── LICENSE
├── CONTRIBUTING.md
├── README.md
├── usr/
│   ├── local/bin/
│   │   ├── helwan-welcome-app
│   │   └── helwan-welcome-first-run
│   └── share/
│       ├── applications/
│       ├── hicolor/
│       └── helwan-welcome-app/
│           ├── helwan-welcome-app.py
│           ├── feedback_tab.py
│           ├── services_tab.py
│           ├── helwan_tools.py
│           ├── system_utils.py
│           ├── sources/
│           └── locales/
```

## Configuration and data

The application uses Qt's `QSettings` with the organization and application names `Helwan` and `WelcomeApp` to store user preferences, including the selected interface language, theme, and first-run state.

Per-user startup settings are stored under:

```text
~/.config/autostart/
```

## Contributing

Contributions, bug reports, translation updates, and suggestions are welcome.

1. Fork the repository.
2. Create a branch for your change.
3. Make and test the change on a compatible Helwan Linux or Arch Linux system.
4. Submit a pull request with a clear description of the change.

For translation work, update the relevant `.po` file and provide the corresponding compiled `.mo` catalog when required by the project workflow.

Please avoid documenting a feature as available unless it is implemented and tested in the application.

## License

Helwan Welcome is distributed under the **GNU General Public License, version 3**. See the [`LICENSE`](LICENSE) file for the complete license text.

## Links

- **Repository:** https://github.com/helwan-linux/welcome_lts
- **Helwan Linux:** https://github.com/helwan-linux
- **Website:** https://helwan-linux.github.io/helwanlinux/
- **Feedback email:** helwanlinux@gmail.com
- **YouTube:** https://www.youtube.com/@HelwanO.S
