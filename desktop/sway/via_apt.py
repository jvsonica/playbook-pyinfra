from aptinstall import apt_install

# Wayland session, selectable from the GDM login screen
apt_install(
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
        "python3-gi",  # waybar popups, flameshot copy
        "python3-dbus",  # needed for copy script with flameshot outputs
        "gir1.2-gtk-3.0",
        "xdg-desktop-portal-wlr",  # screen sharing
    ],
)
