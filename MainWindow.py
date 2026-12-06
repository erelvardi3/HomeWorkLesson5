import sys

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QHBoxLayout, QLabel, QMainWindow, QSlider, QVBoxLayout, QWidget


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Main Window")
        self.resize(500, 380)

        central_widget = QWidget(self)
        main_layout = QHBoxLayout(central_widget)

        body_panel = QWidget(central_widget)
        body_layout = QVBoxLayout(body_panel)

        self.body_card = QLabel("Body\n1", body_panel)
        self.body_card.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.body_card.setMinimumSize(220, 240)
        self.numeric_display = QLabel("0", body_panel)
        self.numeric_display.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.numeric_display.setFixedSize(80, 40)
        self.numeric_display.setStyleSheet(
            "QLabel { border: 1px solid #555; padding: 4px; }"
        )
        body_layout.addWidget(self.body_card, 1)
        body_layout.addWidget(
            self.numeric_display, alignment=Qt.AlignmentFlag.AlignHCenter
        )

        temperature_panel = QWidget(central_widget)
        self.temperature_layout = QVBoxLayout(temperature_panel)
        temperature_label = QLabel("Temperature", temperature_panel)
        temperature_label.setAlignment(Qt.AlignmentFlag.AlignHCenter)

        self.temperature_slider = QSlider(Qt.Orientation.Vertical, temperature_panel)
        self.temperature_slider.setRange(0, 200)
        self.temperature_slider.setValue(0)
        self.temperature_slider.valueChanged.connect(self.update_body_color)
        self.temperature_slider.valueChanged.connect(self.update_numeric_display)

        self.temperature_layout.addWidget(temperature_label)
        self.temperature_layout.addWidget(
            self.temperature_slider, 1, alignment=Qt.AlignmentFlag.AlignHCenter
        )

        main_layout.addWidget(temperature_panel)
        main_layout.addWidget(body_panel, 1)
        self.setCentralWidget(central_widget)

        initial_value = self.temperature_slider.value()
        self.update_body_color(initial_value)
        self.update_numeric_display(initial_value)


    def update_body_color(self, value):
        ratio = value / 200
        red = int(255 * ratio)


        self.body_card.setStyleSheet(
                    f"QLabel {{ border: 2px solid #555; border-radius: 6px; padding: 16px; background-color: rgb({red}, 0, 0); color: #ffffff; }}"
                )


    def update_numeric_display(self, value):
        self.numeric_display.setText(str(value))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())