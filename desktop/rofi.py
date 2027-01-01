from pathlib import Path

from pyinfra import host
from pyinfra.facts.files import File
from pyinfra.facts.server import Which
from pyinfra.operations import files, git, server

home = str(Path.home())
themes_dir = f"{home}/.local/share/rofi/themes"

if not host.get_fact(Which, command="rofi"):
    server.shell(commands=["brew install rofi"])

# One theme from the collection tells whether it was already installed
if not host.get_fact(File, path=f"{themes_dir}/rounded-nord-dark.rasi"):
    git.repo(
        src="https://github.com/lr-tech/rofi-themes-collection.git",
        dest="/tmp/rofi-themes-collection",
        pull=False,
    )

    files.directory(
        path=themes_dir,
        present=True,
    )

    server.shell(commands=[f"cp -r /tmp/rofi-themes-collection/themes/* {themes_dir}/"])

    files.directory(
        path="/tmp/rofi-themes-collection",
        present=False,
    )
