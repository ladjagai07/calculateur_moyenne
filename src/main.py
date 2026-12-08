"""Point d'entrée : python -m src.main"""

from __future__ import annotations

import logging

from .interface import Application
from .theme import appliquer_theme

def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s : %(message)s",
    )
    app = Application()
    appliquer_theme(app)
    app.mainloop()


if __name__ == "__main__":
    main()
