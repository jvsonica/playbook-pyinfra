from pyinfra import host
from pyinfra.facts.server import Which
from pyinfra.operations import server

# Brew package -> command it installs, used to check if it's already there
BREW_PACKAGES = {
    "jq": "jq",
    "awscli": "aws",
    "fzf": "fzf",
    "zoxide": "zoxide",
    "git-delta": "delta",
    "lazygit": "lazygit",
}

for package, command in BREW_PACKAGES.items():
    if not host.get_fact(Which, command=command):
        server.shell(commands=[f"brew install {package}"])
