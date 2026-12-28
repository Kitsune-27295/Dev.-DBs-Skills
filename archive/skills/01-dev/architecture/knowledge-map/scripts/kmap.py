"""Entry point: python scripts/kmap.py --help"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from kmaplib.cli import main  # noqa: E402

if __name__ == "__main__":
    raise SystemExit(main())
