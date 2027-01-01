from aptinstall import apt_install

apt_install(
    packages=[
        "i3",
        "feh",  # wallpaper
        "polybar",
        "suckless-tools",  # provides dmenu
        "imagemagick",  # used by betterlockscreen
        "picom",  # x11 compositor, used for window transparency
        "xclip",
    ],
)
