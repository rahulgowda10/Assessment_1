# GenAI Acknowledgement:
# I acknowledge the use of OpenAI ChatGPT
# (https://chatgpt.com/) to review my code
# and provide feedback on potential improvements.
# The application code was written by me.

"""PySide6 Graphical User Interface entry point for Student Gradebook."""

import sys
from PySide6.QtWidgets import QApplication

from database import schema
from gui.main_window import MainWindow


def main():
    """Initialise database and start PySide6 event loop."""
    schema.initialize_database()
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
