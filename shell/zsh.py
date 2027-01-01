from pathlib import Path

from pyinfra import host
from pyinfra.facts.files import Directory
from pyinfra.facts.server import Users
from pyinfra.operations import git, server

from aptinstall import apt_install

home = str(Path.home())
user = Path.home().name
oh_my_zsh_dir = f"{home}/.oh-my-zsh"
plugins_dir = f"{oh_my_zsh_dir}/custom/plugins"

apt_install(packages=["zsh"])

if not host.get_fact(Directory, path=oh_my_zsh_dir):
    server.shell(commands=["curl -sL https://raw.github.com/ohmyzsh/ohmyzsh/master/tools/install.sh | bash -"])

# Plugins are only cloned when missing. Update them with git pull in their directory
if not host.get_fact(Directory, path=f"{plugins_dir}/zsh-autosuggestions/.git"):
    git.repo(
        src="https://github.com/zsh-users/zsh-autosuggestions",
        dest=f"{plugins_dir}/zsh-autosuggestions",
    )

if not host.get_fact(Directory, path=f"{plugins_dir}/zsh-syntax-highlighting/.git"):
    git.repo(
        src="https://github.com/zsh-users/zsh-syntax-highlighting",
        dest=f"{plugins_dir}/zsh-syntax-highlighting",
    )

if not host.get_fact(Directory, path=f"{plugins_dir}/zsh-fzf-history-search/.git"):
    git.repo(
        src="https://github.com/joshskidmore/zsh-fzf-history-search",
        dest=f"{plugins_dir}/zsh-fzf-history-search",
    )

# Only change shell if not already zsh
user_info = host.get_fact(Users).get(user)
current_shell = user_info.get("shell") if user_info else None

if current_shell != "/bin/zsh":
    server.shell(commands=[f"chsh -s /bin/zsh {user}"], _sudo=True)
