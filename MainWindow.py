import sys
from pathlib import Path
from About import About

from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import (
    QApplication,
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QPushButton,
    QSlider,
    QVBoxLayout,
    QWidget,
)

from Body import Body
from GraphWindow import GraphWindow

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.graph_window = GraphWindow(self)
        self.about_window = None

        self.counter = 0
        self.time_list = []
        self.body1_temperatures = []
        self.body2_temperatures = []

        self.body1 = None
        self.body2 = None
        self.dt = 0.01

        self.setWindowTitle("Main Window")
        self.resize(1000, 440)

        central_widget = QWidget(self)
        main_layout = QHBoxLayout(central_widget)

        body_area = QWidget(central_widget)
        body_area_layout = QVBoxLayout(body_area)
        body_row = QHBoxLayout()
        body_row.setSpacing(0)

        self.body_card = QLabel("Body\n1", body_area)
        self.body_card.setObjectName("bodyCard")
        self.body_card.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.body_card.setMinimumSize(220, 240)
        self.second_body_card = QLabel("Body\n2", body_area)
        self.second_body_card.setObjectName("secondBodyCard")
        self.second_body_card.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.second_body_card.setMinimumSize(220, 240)

        conductor = QFrame(body_area)
        conductor.setObjectName("conductor")
        conductor.setFixedSize(180, 28)

        conductor_panel = QWidget(body_area)
        conductor_panel.setFixedWidth(180)
        conductor_panel.setMinimumHeight(240)
        conductor_layout = QGridLayout(conductor_panel)
        conductor_layout.setContentsMargins(0, 0, 0, 0)
        conductor_layout.setSpacing(0)
        conductor_layout.setRowMinimumHeight(0, 106)
        conductor_layout.setRowMinimumHeight(1, 28)
        conductor_layout.setRowMinimumHeight(2, 106)
        conductor_layout.setRowStretch(0, 1)
        conductor_layout.setRowStretch(2, 1)

        conductivity_panel = QWidget(conductor_panel)
        conductivity_layout = QVBoxLayout(conductivity_panel)
        conductivity_layout.setContentsMargins(0, 0, 0, 0)
        conductivity_layout.setSpacing(4)
        conductivity_label = QLabel("Conductivity", conductivity_panel)
        conductivity_label.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        self.conductivity_display = QLabel("0.00", conductivity_panel)
        self.conductivity_display.setObjectName("numericDisplay")
        self.conductivity_display.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.conductivity_display.setFixedSize(140, 32)
        conductivity_layout.addWidget(conductivity_label)
        conductivity_layout.addWidget(
            self.conductivity_display, alignment=Qt.AlignmentFlag.AlignHCenter
        )

        conductor_layout.addWidget(
            conductivity_panel,
            0,
            0,
            alignment=Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignBottom,
        )
        conductor_layout.addWidget(
            conductor, 1, 0, alignment=Qt.AlignmentFlag.AlignHCenter
        )
        self.toggle_button = QPushButton("Start", conductor_panel)
        self.toggle_button.setObjectName("startStopButton")
        self.toggle_button.setCheckable(True)
        self.toggle_button.toggled.connect(self.update_toggle_button_text)
        conductor_layout.addWidget(
            self.toggle_button,
            2,
            0,
            alignment=Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop,
        )

        body_row.addWidget(self.body_card, 1)
        body_row.addWidget(conductor_panel)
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

        self.open_graph_window_button = QPushButton("Open Graph Window", body_area)
        self.open_graph_window_button.setObjectName("openGraphWindowButton")
        self.open_graph_window_button.clicked.connect(self.open_graph_window)
        body_area_layout.addWidget(
            self.open_graph_window_button, alignment=Qt.AlignmentFlag.AlignHCenter
        )

        self.about_button = QPushButton("About", body_area)
        self.about_button.setObjectName("aboutButton")
        self.about_button.clicked.connect(self.open_about_window)
        body_area_layout.addWidget(
            self.about_button, alignment=Qt.AlignmentFlag.AlignHCenter
        )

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
        stylesheet_path = Path(__file__).resolve().with_name("style.qss")
        self.setStyleSheet(stylesheet_path.read_text(encoding="utf-8"))

        self.set_initial_values(mass = 10.0, heat_capacity = 0.4, temperature = 0.0, conductivity = 1.0)

        initial_value = self.temperature_slider.value()
        self.update_body_color(initial_value)
        self.update_numeric_display(initial_value)

        second_initial_value = self.second_temperature_slider.value()
        self.update_second_body_color(second_initial_value)
        self.update_second_numeric_display(second_initial_value)

        self.timer = QTimer(self)
        self.timer.setInterval(10)
        self.timer.timeout.connect(self.on_timer_tick)


    def _create_display_panel(
        self, parent: QWidget
    ) -> tuple[QWidget, QLabel, QLabel, QLabel]:
        panel = QWidget(parent)
        layout = QVBoxLayout(panel)
        displays = []

        for label_text in ("Temp", "mass", "H.Cap"):
            row = QHBoxLayout()
            display_label = QLabel(label_text, panel)
            display = QLabel("0.00", panel)
            display.setObjectName("numericDisplay")
            display.setAlignment(Qt.AlignmentFlag.AlignCenter)
            display.setFixedSize(140, 32)
            row.addWidget(display_label)
            row.addWidget(display)
            layout.addLayout(row)
            displays.append(display)

        return panel, displays[0], displays[1], displays[2]


    def set_initial_values(self, mass, heat_capacity, temperature, conductivity):
        self.mass_display.setText(f"{mass:.2f} kg")
        self.heat_capacity_display.setText(f"{heat_capacity:.2f} J/(kg·°C)")
        self.temperature_slider.setValue(int(temperature))
        self.second_mass_display.setText(f"{mass:.2f} kg")
        self.second_heat_capacity_display.setText(f"{heat_capacity:.2f} J/(kg·°C)")
        self.second_temperature_slider.setValue(int(temperature))
        self.conductivity_display.setText(f"{conductivity:.2f} W/(m·K)")

    def open_graph_window(self):
        self.graph_window.show()
        self.graph_window.raise_()
        self.graph_window.activateWindow()


    def open_about_window(self):
        if self.about_window is None:
            self.about_window = About()
        self.about_window.show()
        self.about_window.raise_()
        self.about_window.activateWindow()


    def update_toggle_button_text(self, checked):
        if checked:
            self.toggle_button.setText("Stop")

            self.body1 = Body(float(self.mass_display.text().split()[0]), float(self.temperature_slider.value()), float(self.heat_capacity_display.text().split()[0]))
            self.body2 = Body(float(self.second_mass_display.text().split()[0]), float(self.second_temperature_slider.value()), float(self.second_heat_capacity_display.text().split()[0]))

            self.counter = 0
            self.time_list = []
            self.body1_temperatures = []
            self.body2_temperatures = []

            self.timer.start()

        else:
            self.toggle_button.setText("Start")
            self.timer.stop()


    def on_timer_tick(self):
        if self.body1 is None or self.body2 is None:
            return

        conductivity = float(self.conductivity_display.text().split()[0])

        i1 = conductivity * (self.body2.temperature - self.body1.temperature)
        i2 = conductivity * (self.body1.temperature - self.body2.temperature)

        q1 = i1 * self.dt
        q2 = i2 * self.dt

        t1 = self.body1.add_heat(q1)
        t2 = self.body2.add_heat(q2)

        self.body1_temperatures.append(t1)
        self.body2_temperatures.append(t2)
        self.counter += 1
        self.time_list.append(self.counter * self.dt)

        self.temperature_slider.setValue(int(t1))
        self.update_numeric_display(t1)

        self.second_temperature_slider.setValue(int(t2))
        self.update_second_numeric_display(t2)


    def update_body_color(self, value):
        ratio = value / 200
        red = int(255 * ratio)
        self.body_card.setStyleSheet(f"background-color: rgb({red}, 0, 0);")


    def update_numeric_display(self, value):
        self.numeric_display.setText(f"{value:.2f} °C")


    def update_second_body_color(self, value):
        ratio = value / 200
        red = int(255 * ratio)
        self.second_body_card.setStyleSheet(f"background-color: rgb({red}, 0, 0);")


    def update_second_numeric_display(self, value):
        self.second_numeric_display.setText(f"{value:.2f} °C")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())