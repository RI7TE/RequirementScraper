
from __future__ import annotations
import sys

from pathlib import Path


sys.path.append(str(Path(__file__).absolute().parent))

from scrape_requirements import main


if __name__ == "__main__":
    main(sys.argv)
    sys.exit(0)
else:
    print("This script is intended to be run as a standalone program.")
    print("Please run it directly, not as an import.")
    sys.exit(1)
