from tkinter import Tk

from app.config import APP_TITLE
from app.database import initialize_database
from app.seed import seed_all
from app.ui.main_window import MainWindow
from app.ui.styles import configure_styles


def main() -> None:
    initialize_database()
    seed_all()

    root = Tk()
    root.title(APP_TITLE)
    configure_styles(root)
    MainWindow(root)
    root.mainloop()


if __name__ == "__main__":
    main()
