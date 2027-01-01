from aptinstall import apt_install

apt_install(
    packages=[
        "build-essential",
        "curl",
        "git",
        "python3-apt",
        "python3-pip",
        "python3-virtualenv",
        "python3-venv",
        "zsh",
        "tmux",
        "ripgrep",
        "stow",
        "fd-find",
        "unzip",
        "htop",
        "sshfs",
        "pavucontrol",
    ],
)
