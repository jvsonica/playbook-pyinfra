from aptinstall import apt_install

# Used by both i3 and sway
apt_install(
    packages=[
        "dunst",
        "fontconfig",
        "gsimplecal",
        "dex",  # xdg autostart
        "playerctl",
    ],
)
