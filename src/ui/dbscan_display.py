from PySide6.QtWidgets import QVBoxLayout, QWidget, QFileDialog, QLabel
from x_display import XDisplay


class DBSCANDisplay(XDisplay):
    def __init__(self, parent:QWidget=None):
        super().__init__(parent)
        self.load_data_trigger = self.load_data

        # Create the layout and widgets
        layout = QVBoxLayout()
        self.label = QLabel("DBSCAN Algorithm Display")

        # Add widgets to the layout
        layout.addWidget(self.label)
        self.setLayout(layout)

    def load_data(self):
        # Open a file dialog to select a data file
        file_name, _ = QFileDialog.getOpenFileName(self, "Open Data File", "", "Data Files (*.csv *.txt)")
        if file_name:
            # Here you would typically load and process the data
            self.label.setText(f"Loaded data from: {file_name}")