import csv
import sys
from pathlib import Path


from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure
from PySide6.QtCore import QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import (
    QApplication,
    QComboBox,
    QFileDialog,
    QHBoxLayout,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class GraphWindow(QMainWindow):
    def __init__(self, main_window=None):
        super().__init__()
        self.main_window = main_window
        self.setWindowTitle("Temperature Graph")
        self.resize(900, 600)

        central_widget = QWidget(self)
        main_layout = QVBoxLayout(central_widget)

        self.figure = Figure(figsize=(7, 4), dpi=100)
        self.ax = self.figure.add_subplot(111)
        self.canvas = FigureCanvasQTAgg(self.figure)
        self.canvas.setObjectName("plotArea")
        main_layout.addWidget(self.canvas, 1)

        controls_layout = QHBoxLayout()
        self.body_selector = QComboBox(central_widget)
        self.body_selector.setObjectName("bodySelector")
        self.body_selector.addItems(["Body 1", "Body 2"])

        self.plot_button = QPushButton("Plot Temperature", central_widget)
        self.plot_button.setObjectName("plotTemperatureButton")
        self.plot_button.clicked.connect(self.plot_selected_body_temperature)
        
        self.clear_button = QPushButton("Clear All", central_widget)
        self.clear_button.setObjectName("clearAllButton")
        self.clear_button.clicked.connect(self.clear_plot)

        self.export_button = QPushButton("Export to csv", central_widget)
        self.export_button.setObjectName("exportCsvButton")
        self.export_button.clicked.connect(self.export_to_csv)

        controls_layout.addWidget(self.body_selector)
        controls_layout.addStretch()
        controls_layout.addWidget(self.plot_button)
        controls_layout.addWidget(self.clear_button)
        controls_layout.addWidget(self.export_button)
        main_layout.addLayout(controls_layout)

        self.setCentralWidget(central_widget)
        stylesheet_path = Path(__file__).resolve().with_name("style.qss")
        stylesheet = stylesheet_path.read_text(encoding="utf-8")
        arrow_path = stylesheet_path.with_name("down-arrow.svg").resolve().as_posix()
        stylesheet = stylesheet.replace(
            "url(down-arrow.svg)", f'url("{arrow_path}")'
        )
        self.setStyleSheet(stylesheet)



    def plot_selected_body_temperature(self):
        if self.main_window is None:
            return

        selected_body = self.body_selector.currentText()

        if selected_body == 'Body 1':
            self.ax.plot(self.main_window.time_list, self.main_window.body1_temperatures)

        elif selected_body == 'Body 2':
            self.ax.plot(self.main_window.time_list, self.main_window.body2_temperatures)

        self.canvas.draw_idle()
    
    def clear_plot(self):
        self.ax.clear()
        self.canvas.draw_idle()

    def export_to_csv(self):
        filename, _ = QFileDialog.getSaveFileName(
            self, "Export CSV", "", "CSV Files (*.csv)"
        )
        if not filename:
            return

        if self.main_window is None:
            return

        with open(filename, "w", newline="", encoding="utf-8") as csv_file:
            writer = csv.writer(csv_file)
            writer.writerow(["Time", "Body 1 Temperature", "Body 2 Temperature"])

            for t, temp1, temp2, in zip(self.main_window.time_list, self.main_window.body1_temperatures, self.main_window.body2_temperatures):
                writer.writerow([t, temp1, temp2])

        QDesktopServices.openUrl(QUrl.fromLocalFile(filename))



if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = GraphWindow()
    window.show()
    sys.exit(app.exec())