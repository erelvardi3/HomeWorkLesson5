import math
import sys
from pathlib import Path

from PySide6.QtCore import QRectF, Qt
from PySide6.QtGui import QColor, QPainter, QPainterPath, QPen
from PySide6.QtWidgets import (
    QApplication,
    QComboBox,
    QHBoxLayout,
    QMainWindow,
    QPushButton,
    QStyle,
    QStyleOption,
    QVBoxLayout,
    QWidget,
)


class CosinePlotArea(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("plotArea")
        self.setMinimumSize(640, 420)
        self._curve = []

    def clear(self):
        self._curve = []
        self.update()

    def set_curve(self, points):
        self._curve = points
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        style_option = QStyleOption()
        style_option.initFrom(self)
        self.style().drawPrimitive(
            QStyle.PrimitiveElement.PE_Widget, style_option, painter, self
        )

        plot_rect = QRectF(self.rect()).adjusted(48, 20, -20, -38)
        if plot_rect.width() <= 0 or plot_rect.height() <= 0:
            painter.end()
            return

        painter.fillRect(plot_rect, QColor("#ffffff"))

        grid_pen = QPen(QColor("#e3e8ed"), 1)
        painter.setPen(grid_pen)
        for step in range(5):
            y = plot_rect.top() + step * plot_rect.height() / 4
            painter.drawLine(plot_rect.left(), y, plot_rect.right(), y)
        for step in range(5):
            x = plot_rect.left() + step * plot_rect.width() / 4
            painter.drawLine(x, plot_rect.top(), x, plot_rect.bottom())

        axis_pen = QPen(QColor("#45515b"), 1.5)
        painter.setPen(axis_pen)
        zero_y = plot_rect.top() + plot_rect.height() / 2
        painter.drawLine(plot_rect.left(), zero_y, plot_rect.right(), zero_y)

        painter.setPen(QColor("#263445"))
        for x, label in (
            (plot_rect.left(), "0"),
            (plot_rect.left() + plot_rect.width() / 2, "π"),
            (plot_rect.right(), "2π"),
        ):
            painter.drawText(
                QRectF(x - 20, plot_rect.bottom() + 8, 40, 20),
                Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop,
                label,
            )

        if self._curve:
            path = QPainterPath()
            for index, (x, y) in enumerate(self._curve):
                point_x = plot_rect.left() + x / (2 * math.pi) * plot_rect.width()
                point_y = plot_rect.top() + (1 - y) / 2 * plot_rect.height()
                if index == 0:
                    path.moveTo(point_x, point_y)
                else:
                    path.lineTo(point_x, point_y)

            painter.setPen(QPen(QColor("#2f80bd"), 2.5))
            painter.drawPath(path)

        painter.end()


class GraphWindow(QMainWindow):
    def __init__(self, main_window=None):
        super().__init__()
        self.main_window = main_window
        self.setWindowTitle("Temperature Graph")
        self.resize(900, 600)

        central_widget = QWidget(self)
        main_layout = QVBoxLayout(central_widget)

        self.plot_area = CosinePlotArea(central_widget)
        main_layout.addWidget(self.plot_area, 1)

        controls_layout = QHBoxLayout()
        self.body_selector = QComboBox(central_widget)
        self.body_selector.setObjectName("bodySelector")
        self.body_selector.addItems(["Body 1", "Body 2"])

        self.plot_button = QPushButton("Plot Temperature", central_widget)
        self.plot_button.setObjectName("plotTemperatureButton")
        self.plot_button.clicked.connect(self.plot_placeholder_cosine)
        self.clear_button = QPushButton("Clear All", central_widget)
        self.clear_button.setObjectName("clearAllButton")
        self.clear_button.clicked.connect(self.clear_plot)
        self.export_button = QPushButton("Export to csv", central_widget)
        self.export_button.setObjectName("exportCsvButton")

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

    def plot_placeholder_cosine(self):
        self.plot_area.clear()
        sample_count = 241
        points = [
            (
                2 * math.pi * index / (sample_count - 1),
                math.cos(2 * math.pi * index / (sample_count - 1)),
            )
            for index in range(sample_count)
        ]
        self.plot_area.set_curve(points)

    def clear_plot(self):
        self.plot_area.clear()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = GraphWindow()
    window.show()
    sys.exit(app.exec())