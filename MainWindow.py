import sys

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication,
    QFrame,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QSlider,
    QVBoxLayout,
    QWidget,
)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Main Window")
        self.resize(1000, 440)

        central_widget = QWidget(self)
        main_layout = QHBoxLayout(central_widget)

        body_area = QWidget(central_widget)
        body_area_layout = QVBoxLayout(body_area)
        body_row = QHBoxLayout()
        body_row.setSpacing(0)

        self.body_card = QLabel("Body\n1", body_area)
        self.body_card.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.body_card.setMinimumSize(220, 240)
        self.second_body_card = QLabel("Body\n2", body_area)
        self.second_body_card.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.second_body_card.setMinimumSize(220, 240)
        self.second_body_card.setStyleSheet(
            "QLabel { border: 2px solid #555; border-radius: 6px; padding: 16px; }"
        )

        conductor = QFrame(body_area)
        conductor.setFixedSize(180, 28)
        conductor.setStyleSheet(
            "QFrame {"
            " border: 2px solid #45515b;"
            " border-radius: 6px;"
            " background-color: qlineargradient("
            "x1:0, y1:0, x2:0, y2:1,"
            "stop:0 #dbe3e9, stop:0.45 #8e9ba5, stop:1 #59656f);"
            "}"
        )

        body_row.addWidget(self.body_card, 1)
        body_row.addWidget(conductor, alignment=Qt.AlignmentFlag.AlignVCenter)
        body_row.addWidget(self.second_body_card, 1)
        body_area_layout.addLayout(body_row, 1)

        first_display_panel, self.numeric_display, self.mass_display, self.heat_capacity_display = (
            self._create_display_panel(body_area)
        )
        second_display_panel, self.second_numeric_display, self.second_mass_display, self.second_heat_capacity_display = (
            self._create_display_panel(body_area)
        )

        display_row = QHBoxLayout()
        display_row.addWidget(first_display_panel, 1)
        display_spacer = QWidget(body_area)
        display_spacer.setFixedWidth(180)
        display_row.addWidget(display_spacer)
        display_row.addWidget(second_display_panel, 1)
        body_area_layout.addLayout(display_row)

        temperature_panel = QWidget(central_widget)
        temperature_layout = QVBoxLayout(temperature_panel)
        temperature_label = QLabel("Temperature", temperature_panel)
        temperature_label.setAlignment(Qt.AlignmentFlag.AlignHCenter)

        self.temperature_slider = QSlider(Qt.Orientation.Vertical, temperature_panel)
        self.temperature_slider.setRange(0, 200)
        self.temperature_slider.setValue(0)
        self.temperature_slider.valueChanged.connect(self.update_body_color)
        self.temperature_slider.valueChanged.connect(self.update_numeric_display)

        temperature_layout.addWidget(temperature_label)
        temperature_layout.addWidget(
            self.temperature_slider, 1, alignment=Qt.AlignmentFlag.AlignHCenter
        )

        second_temperature_panel = QWidget(central_widget)
        second_temperature_layout = QVBoxLayout(second_temperature_panel)
        second_temperature_label = QLabel("Temperature", second_temperature_panel)
        second_temperature_label.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        self.second_temperature_slider = QSlider(
            Qt.Orientation.Vertical, second_temperature_panel
        )
        self.second_temperature_slider.setRange(0, 200)
        self.second_temperature_slider.setValue(0)
        self.second_temperature_slider.valueChanged.connect(self.update_second_body_color)
        self.second_temperature_slider.valueChanged.connect(self.update_second_numeric_display)
        second_temperature_layout.addWidget(second_temperature_label)
        second_temperature_layout.addWidget(
            self.second_temperature_slider,
            1,
            alignment=Qt.AlignmentFlag.AlignHCenter,
        )

        main_layout.addWidget(temperature_panel)
        main_layout.addWidget(body_area, 1)
        main_layout.addWidget(second_temperature_panel)
        self.setCentralWidget(central_widget)

        initial_value = self.temperature_slider.value()
        self.update_body_color(initial_value)
        self.update_numeric_display(initial_value)

    def _create_display_panel(
        self, parent: QWidget
    ) -> tuple[QWidget, QLabel, QLabel, QLabel]:
        panel = QWidget(parent)
        layout = QVBoxLayout(panel)
        box_style = "QLabel { border: 1px solid #555; padding: 4px; }"
        displays = []

        for label_text in ("Temp", "mass", "H.Cap"):
            row = QHBoxLayout()
            display_label = QLabel(label_text, panel)
            display = QLabel("0.00", panel)
            display.setAlignment(Qt.AlignmentFlag.AlignCenter)
            display.setFixedSize(90, 32)
            display.setStyleSheet(box_style)
            row.addWidget(display_label)
            row.addWidget(display)
            layout.addLayout(row)
            displays.append(display)

        return panel, displays[0], displays[1], displays[2]

    def update_body_color(self, value):
        ratio = value / 200
        red = int(255 * ratio)
        self.body_card.setStyleSheet(
            f"QLabel {{ border: 2px solid #555; border-radius: 6px; "
            f"padding: 16px; background-color: rgb({red}, 0, 0); color: #ffffff; }}"
        )


    def update_numeric_display(self, value):
        self.numeric_display.setText(f"{value:.2f}")


    def update_second_body_color(self, value):
        ratio = value / 200
        red = int(255 * ratio)
        self.second_body_card.setStyleSheet(
            f"QLabel {{ border: 2px solid #555; border-radius: 6px; "
            f"padding: 16px; background-color: rgb({red}, 0, 0); color: #ffffff; }}"
        )


    def update_second_numeric_display(self, value):
        self.second_numeric_display.setText(f"{value:.2f}")    

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())