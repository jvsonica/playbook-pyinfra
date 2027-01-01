import importlib

from pyinfra import host

from autoimport import auto_import

# Shared by both window managers
auto_import("desktop")

# Only what the chosen one needs, from desktop/i3 or desktop/sway
importlib.import_module(f"desktop.{host.data.wm}")
