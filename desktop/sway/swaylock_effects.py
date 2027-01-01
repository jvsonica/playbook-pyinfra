from pyinfra import host
from pyinfra.facts.files import File
from pyinfra.operations import apt, files, git, server

version = "v1.7.0.0"
src_dir = "/tmp/swaylock-effects"

# swaylock with a clock, replaces betterlockscreen on sway. Installed to /usr/local so
# it takes precedence over the apt swaylock, which provides /etc/pam.d/swaylock.
if not host.get_fact(File, path="/usr/local/bin/swaylock"):
    apt.packages(
        packages=[
            "swaylock",
            "git",
            "gcc",
            "meson",
            "ninja-build",
            "pkg-config",
            "scdoc",
            "libwayland-dev",
            "wayland-protocols",
            "libxkbcommon-dev",
            "libcairo2-dev",
            "libgdk-pixbuf-2.0-dev",  # jpg backgrounds
            "libpam0g-dev",
        ],
        present=True,
        update=True,
        cache_time=3600,
        _sudo=True,
    )

    git.repo(
        src="https://github.com/jirutka/swaylock-effects.git",
        dest=src_dir,
        branch=version,
        pull=False,
    )

    server.shell(
        commands=[
            f"meson setup {src_dir}/build {src_dir} --prefix=/usr/local --buildtype=release"
            " -Dwerror=false -Dpam=enabled -Dgdk-pixbuf=enabled",
            f"ninja -C {src_dir}/build",
        ],
    )

    server.shell(
        commands=[f"ninja -C {src_dir}/build install"],
        _sudo=True,
    )

    files.directory(
        path=src_dir,
        present=False,
        _sudo=True,  # the install step leaves root-owned logs in the build dir
    )
