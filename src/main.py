"""Point d'entrée : python -m src.main"""

from __future__ import annotations

import logging

from .interface import Application


def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s : %(message)s",
    )
    Application().mainloop()


if __name__ == "__main__":
    main()
