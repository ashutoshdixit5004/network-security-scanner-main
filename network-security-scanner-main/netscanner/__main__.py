"""Allow running the package via ``python -m netscanner``."""

import sys

from .cli import main

sys.exit(main())
