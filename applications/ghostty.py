from pyinfra import host
from pyinfra.facts.server import Command, Which
from pyinfra.operations import apt, server

if not host.get_fact(Which, command="ghostty"):
    apt.deb(
        src=(
            "https://github.com/mkasberg/ghostty-ubuntu/releases/download/"
            "1.3.1-0-ppa2/ghostty_1.3.1-0.ppa2_amd64_24.04.deb"
        ),
        _sudo=True,
    )

# Set as default x-terminal-emulator
current = host.get_fact(Command, command="readlink /etc/alternatives/x-terminal-emulator || true")
if current != "/usr/bin/ghostty":
    server.shell(
        commands=["update-alternatives --set x-terminal-emulator /usr/bin/ghostty"],
        _sudo=True,
    )
