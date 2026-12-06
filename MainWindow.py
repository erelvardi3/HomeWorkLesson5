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

        self.body_card = QLabel("Body\n1", central_widget)
        self.body_card.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.body_card.setMinimumSize(220, 240)

        temperature_panel = QWidget(central_widget)
        self.temperature_layout = QVBoxLayout(temperature_panel)
        temperature_label = QLabel("Temperature", temperature_panel)
        temperature_label.setAlignment(Qt.AlignmentFlag.AlignHCenter)

        self.temperature_slider = QSlider(Qt.Orientation.Vertical, temperature_panel)
        self.temperature_slider.setRange(0, 200)
        self.temperature_slider.setValue(0)
        self.temperature_slider.valueChanged.connect(self.update_body_color)

        self.temperature_layout.addWidget(temperature_label)
        self.temperature_layout.addWidget(
            self.temperature_slider, 1, alignment=Qt.AlignmentFlag.AlignHCenter
        )

        main_layout.addWidget(temperature_panel)
        main_layout.addWidget(self.body_card, 1)
        self.setCentralWidget(central_widget)

        self.update_body_color(self.temperature_slider.value())


    def update_body_color(self, value):
        ratio = value / 200
        red = int(255 * ratio)


        self.body_card.setStyleSheet(
                    f"QLabel {{ border: 2px solid #555; border-radius: 6px; padding: 16px; background-color: rgb({red}, 0, 0); color: #ffffff; }}"
                )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())