from pyinfra.operations import apt

# Wayland session, installed alongside i3 and selectable from the GDM login screen
apt.packages(
    packages=[
        "sway",
        "swaybg",  # wallpaper, replaces feh
        "swayidle",  # idle and before-sleep hooks, replaces xss-lock
        "swaylock",  # PAM config and fallback for swaylock_effects.py
        "waybar",  # replaces polybar
        "wl-clipboard",
        "cliphist",  # clipboard history, replaces greenclip
        "grim",  # screenshots from the command line
        "slurp",  # screen region selection
        "jq",  # used by the sway scripts in dotfiles
        "dex",  # xdg autostart
        "playerctl",
        "python3-gi",  # waybar popups, flameshot copy
        "python3-dbus",  # needed for copy script with flameshot outputs
        "gir1.2-gtk-3.0",
        "xdg-desktop-portal-wlr",  # screen sharing
    ],
    present=True,
    update=True,
    cache_time=3600,
    _sudo=True,
)
