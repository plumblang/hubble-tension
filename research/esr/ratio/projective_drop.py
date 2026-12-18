"""Omit only the forest anisotropy cuts, keeping the chosen likelihood fixed."""

from projective_refit import run
from releases import options

if __name__ == "__main__":
    run(options(), drop_only=True)
