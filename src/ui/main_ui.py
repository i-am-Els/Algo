from PySide6.QtWidgets import QApplication

import sys
from pathlib import Path

# Make repository-root imports work when this file is run directly.
repository_root = str(Path(__file__).resolve().parents[2])
if repository_root not in sys.path:
    sys.path.insert(0, repository_root)

from src.ui.main_window import AL_MainWindow

app = QApplication(sys.argv)
window = AL_MainWindow()
window.show()
app.exec()
