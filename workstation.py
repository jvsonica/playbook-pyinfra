from pyinfra import host
from pyinfra.api.exceptions import DeployError

# Checked before the imports below, which queue the operations
if host.data.get("wm") not in ("i3", "sway"):
    raise DeployError("Pick a window manager with --data wm=i3 or --data wm=sway")

import environment as environment  # noqa: E402
import shell as shell  # noqa: E402
import desktop as desktop  # noqa: E402
import applications as applications  # noqa: E402
