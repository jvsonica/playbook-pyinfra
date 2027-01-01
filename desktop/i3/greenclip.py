from pyinfra import host
from pyinfra.facts.files import File
from pyinfra.operations import files

if not host.get_fact(File, path="/usr/local/bin/greenclip"):
    files.download(
        src="https://github.com/erebe/greenclip/releases/download/v4.2/greenclip",
        dest="/usr/local/bin/greenclip",
        mode="0755",
    )
