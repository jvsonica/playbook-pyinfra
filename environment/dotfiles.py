from pathlib import Path

from pyinfra import host
from pyinfra.facts.files import Directory
from pyinfra.operations import git

home = str(Path.home())
dotfiles_dir = f"{home}/Documents/projects/dotfiles"

if not host.get_fact(Directory, path=f"{dotfiles_dir}/.git"):
    git.repo(
        src="https://github.com/jvsonica/dotfiles.git",
        dest=dotfiles_dir,
    )

# server.shell(f"cd {home}/.dotfiles && stow --adopt */ && git restore .")
