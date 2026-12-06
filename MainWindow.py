import sys

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QHBoxLayout, QLabel, QMainWindow, QSlider, QVBoxLayout, QWidget


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Main Window")
        self.resize(500, 320)

        central_widget = QWidget(self)
        main_layout = QHBoxLayout(central_widget)

        body_card = QLabel("Body\n1", central_widget)
        body_card.setAlignment(Qt.AlignmentFlag.AlignCenter)
        body_card.setMinimumSize(220, 240)
        body_card.setStyleSheet(
            "QLabel { border: 2px solid #555; border-radius: 6px; padding: 16px; }"
        )

        temperature_panel = QWidget(central_widget)
        temperature_layout = QVBoxLayout(temperature_panel)
        temperature_label = QLabel("Temperature", temperature_panel)
        temperature_label.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        temperature_slider = QSlider(Qt.Orientation.Vertical, temperature_panel)
        temperature_slider.setRange(0, 100)
        temperature_layout.addWidget(temperature_label)
        temperature_layout.addWidget(
            temperature_slider, 1, alignment=Qt.AlignmentFlag.AlignHCenter
        )

        main_layout.addWidget(temperature_panel)
        main_layout.addWidget(body_card, 1)
        self.setCentralWidget(central_widget)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())