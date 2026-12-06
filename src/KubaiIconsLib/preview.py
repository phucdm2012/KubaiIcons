import sys

import numpy as np
from PySide6.QtCore import Qt
from PySide6.QtGui import QImage, QPixmap
from PySide6.QtWidgets import (
    QApplication,
    QLabel,
    QMainWindow,
    QVBoxLayout,
    QWidget,
)


def show_icon_preview(icon: np.ndarray) -> tuple[QApplication, QMainWindow]:
    existing_app = QApplication.instance()
    app = existing_app if existing_app is not None else QApplication(sys.argv)
    owns_app = existing_app is None

    preview_window = QMainWindow()
    preview_window.setWindowTitle("KubaiIcons")

    central_widget = QWidget()
    preview_window_layout = QVBoxLayout(central_widget)

    height, width, _ = icon.shape
    preview_window.resize(height + 250, width + 250)

    image = QImage(
        icon.tobytes(),
        width,
        height,
        width * 4,
        QImage.Format.Format_RGBA8888,
    )
    preview_label = QLabel()
    preview_label.setPixmap(QPixmap.fromImage(image))
    preview_window_layout.addWidget(
        preview_label,
        alignment=Qt.AlignmentFlag.AlignCenter,
    )
    preview_window.setCentralWidget(central_widget)

    preview_window.show()
    if owns_app:
        app.exec()
    return app, preview_window
