from io import StringIO
from pathlib import Path

from pyinfra import host
from pyinfra.facts.deb import DebPackages
from pyinfra.facts.files import FileContents, Sha256File
from pyinfra.operations import apt, files

home = str(Path.home())
version = "15.0.0"
sha256 = "d84d44e5394ca3949d067b11bb2d94fafb6df51120e020598418ca1cc3ec3de2"
appimage = f"{home}/.local/bin/flameshot"

# The brew cask installs this same AppImage, but its Linux download link is broken
if host.get_fact(Sha256File, path=appimage) != sha256:
    files.download(
        src=(
            f"https://github.com/flameshot-org/flameshot/releases/download/v{version}/"
            f"Flameshot-{version}.x86_64.AppImage"
        ),
        dest=appimage,
        sha256sum=sha256,
        mode="755",
    )

# Lets flameshot start its background process on i3, which copies and pins
service_file = f"{home}/.local/share/dbus-1/services/org.flameshot.Flameshot.service"
service = f"[D-BUS Service]\nName=org.flameshot.Flameshot\nExec={appimage}\n"

if host.get_fact(FileContents, path=service_file) != service.splitlines():
    files.put(src=StringIO(service), dest=service_file)

# The apt version is older and would clash with the AppImage
if "flameshot" in host.get_fact(DebPackages):
    apt.packages(
        packages=["flameshot"],
        present=False,
        _sudo=True,
    )
