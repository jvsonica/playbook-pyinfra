# playbook-pyinfra

Pyinfra playbooks for workstation setup.

## Prerequisites

- Python 3.11+
- `uv`

## Setup

```bash
uv venv
uv pip install pyinfra
```

## Run

```bash
uv run pyinfra inventory.py workstation.py --data wm=sway  # or wm=i3
```

`wm` picks the window manager. Only its own dependencies (`desktop/i3` or `desktop/sway`) are
installed, plus the shared ones in `desktop/`. Add `--dry` to preview the changes.

To run a different playbook, replace `workstation.py` with the file you want.

## Future work

- mise conf to install node and python 3.12 globally.
