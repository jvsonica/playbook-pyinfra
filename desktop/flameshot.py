from io import StringIO
from pathlib import Path

from pyinfra.operations import apt, files

home = str(Path.home())
version = "15.0.0"

# The brew cask installs this same AppImage, but its Linux download link is broken
files.download(
    src=(
        f"https://github.com/flameshot-org/flameshot/releases/download/v{version}/"
        f"Flameshot-{version}.x86_64.AppImage"
    ),
    dest=f"{home}/.local/bin/flameshot",
    sha256sum="d84d44e5394ca3949d067b11bb2d94fafb6df51120e020598418ca1cc3ec3de2",
    mode="755",
)

# Lets flameshot start its background process on i3, which copies and pins
files.put(
    src=StringIO(
        "[D-BUS Service]\n"
        "Name=org.flameshot.Flameshot\n"
        f"Exec={home}/.local/bin/flameshot\n"
    ),
    dest=f"{home}/.local/share/dbus-1/services/org.flameshot.Flameshot.service",
)

apt.packages(
    packages=["flameshot"],
    present=False,
    _sudo=True,
)
