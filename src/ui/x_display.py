from PySide6.QtWidgets import QWidget

class XDisplay(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent=parent)
        self.load_data_trigger = None