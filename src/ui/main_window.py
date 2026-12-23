from PySide6 import QtWidgets, QtGui, QtCore
from PySide6.QtWidgets import QMainWindow, QLabel, QMessageBox, QPushButton, QSizePolicy, QTabWidget

from ..ui.x_display import XDisplay
from ..data.supported_algos import supported_algorithms

class AL_MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Algo Cross Checking Application")
        self.setGeometry(100, 100, 800, 600)

        # Initialize the current state data to None
        self.current_algo_choice = None

        # Create the main layout and widgets
        self.main_layout = QtWidgets.QVBoxLayout()
        self.header_label = QLabel("Algorithm")
        def setLabelFont(obj: QLabel, size:int=-1, bold:bool=False, italics:bool=False):
            font = obj.font()
            if size>0:
                font.setPointSize(size)
            font.setBold(bold)
            font.setItalic(italics)
            return font
        font = setLabelFont(self.header_label, 24, True)
        self.header_label.setFont(font)
    
        self.algo_choice_widget = QtWidgets.QComboBox(self)
        self.algo_choice_widget.addItems([algo["name"] for algo in supported_algorithms.values()])
        self.algo_choice_widget.currentTextChanged.connect(self.on_algo_changed)
        self.algo_choice_widget.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)

        self.header_layout = QtWidgets.QHBoxLayout()
        self.header_layout.addWidget(self.header_label)
        self.header_layout.addWidget(self.algo_choice_widget)

        self.header_widget = QtWidgets.QWidget(self)
        self.header_widget.setLayout(self.header_layout)


        # Main widgets to show algorithm-specific UI components
        initial_algo_key = next(iter(supported_algorithms))
        initial_algo = supported_algorithms[initial_algo_key]

        self.description_label = QLabel(initial_algo["description"] if "description" in initial_algo else "No description available yet.")
        font = setLabelFont(self.description_label, 10, italics=True)
        self.description_label.setFont(font)
        
        self.main_algo_widget:XDisplay = initial_algo["ui"](parent=self) if "ui" in initial_algo else QtWidgets.QWidget()

        self.load_button = QPushButton("Load Data", parent=self)
        self.load_button.clicked.connect(self.load_data)

        # Add widgets and set layout
        self.main_layout.addWidget(self.header_widget)
        self.main_layout.addWidget(self.description_label)
        self.main_layout.addWidget(self.main_algo_widget)
        self.main_layout.addWidget(self.load_button)

        self.main_layout.setStretch(0, 1)
        # self.main_layout.setStretch(1, 1)
        self.main_layout.setStretch(2, 8)
        self.main_layout.setStretch(3, 1)

        self.main_layout.setAlignment(QtCore.Qt.AlignmentFlag.AlignTop)

        self.main_central_widget = QtWidgets.QWidget()
        self.main_central_widget.setLayout(self.main_layout)
        self.setCentralWidget(self.main_central_widget)

        self.main_layout.setContentsMargins(0, 0, 0, 0)
        print(f"Initial algorithm choice: {initial_algo_key}")


    def on_algo_changed(self, algo_name):
        # Update the current algorithm choice based on the selected name
        for key, algo in supported_algorithms.items():
            if algo["name"] == algo_name:
                self.current_algo_choice = key
                break

    def load_data(self):
        if self.main_algo_widget:
            self.main_algo_widget.load_data_trigger()