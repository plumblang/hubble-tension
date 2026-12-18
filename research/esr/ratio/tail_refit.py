"""Apply the regular growth bound with the original starts and all other constraints."""

from pair_refit import run
from releases import options

if __name__ == "__main__":
    run(options(), tail=True)
