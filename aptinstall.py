from pyinfra import host
from pyinfra.facts.deb import DebPackages
from pyinfra.operations import apt


def apt_install(packages: list[str]):
    """Install apt packages, only when at least one is missing.

    apt.packages with update=True shows up as a change whenever the package list
    is out of date, even with nothing to install. This skips it entirely instead.
    """
    installed = host.get_fact(DebPackages)
    missing = [package for package in packages if package not in installed]

    if missing:
        apt.packages(
            packages=missing,
            present=True,
            update=True,
            cache_time=3600,
            _sudo=True,
        )
