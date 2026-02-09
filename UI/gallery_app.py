import os
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLineEdit,
    QListWidget, QListWidgetItem, QLabel, QScrollArea,
    QGridLayout, QFrame
)
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt

from search.search_engine import SearchEngine


class GalleryApp(QWidget):
    def __init__(self, image_folder, index_path):
        super().__init__()

        self.image_folder = image_folder
        self.search_engine = SearchEngine(index_path)

        self.setWindowTitle("AI Image Search Demo")
        self.resize(1200, 700)

        self.init_ui()

    def init_ui(self):
        main_layout = QVBoxLayout(self)

        # 🔍 Search box
        self.search_box = QLineEdit()
        self.search_box.setPlaceholderText("Search keyword (e.g. person, truck)")
        self.search_box.textChanged.connect(self.perform_search)
        main_layout.addWidget(self.search_box)

        # Middle layout
        middle_layout = QHBoxLayout()

        # LEFT PANEL
        left_layout = QVBoxLayout()

        self.image_list = QListWidget()
        self.image_list.itemClicked.connect(self.show_selected_image)
        left_layout.addWidget(QLabel("Matched Images"))
        left_layout.addWidget(self.image_list)

        # Bottom-left preview
        self.preview_label = QLabel("Selected Image Preview")
        self.preview_label.setAlignment(Qt.AlignCenter)
        self.preview_label.setFixedHeight(200)
        self.preview_label.setFrameShape(QFrame.Box)

        left_layout.addWidget(self.preview_label)

        middle_layout.addLayout(left_layout, 3)

        # RIGHT PANEL (GRID)
        self.grid_widget = QWidget()
        self.grid_layout = QGridLayout(self.grid_widget)
        self.grid_layout.setSpacing(10)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setWidget(self.grid_widget)
        self.grid_layout.setAlignment(Qt.AlignTop)


        middle_layout.addWidget(scroll, 7)

        main_layout.addLayout(middle_layout)

    # ----------------------------
    # SEARCH → GRID + LIST
    # ----------------------------
    def perform_search(self):
        keyword = self.search_box.text().strip()
        self.image_list.clear()
        self.clear_grid()

        if not keyword:
            return

        results = self.search_engine.search(keyword)

        # Left list
        for img in results:
            self.image_list.addItem(QListWidgetItem(img))

        # Right grid (4 per row)
        row, col = 0, 0
        for img in results:
            widget = self.create_grid_item(img)
            self.grid_layout.addWidget(widget, row, col)

            col += 1
            if col == 4:
                col = 0
                row += 1
        self.grid_layout.setRowStretch(self.grid_layout.rowCount(), 0)


    # ----------------------------
    # GRID ITEM
    # ----------------------------
    def create_grid_item(self, image_name):
        frame = QFrame()
        frame.setFixedSize(220, 220)  # 🔥 KARE KART
        frame.setFrameShape(QFrame.Box)

        layout = QVBoxLayout(frame)
        layout.setContentsMargins(5, 5, 5, 5)
        layout.setSpacing(5)

        image_path = os.path.join(self.image_folder, image_name)

        image_label = QLabel()
        pixmap = QPixmap(image_path).scaled(
            200, 160,
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation
        )
        image_label.setPixmap(pixmap)
        image_label.setAlignment(Qt.AlignCenter)

        text_label = QLabel(image_name)
        text_label.setAlignment(Qt.AlignCenter)
        text_label.setWordWrap(True)
        text_label.setMaximumHeight(40)

        layout.addWidget(image_label)
        layout.addWidget(text_label)

        return frame

    # ----------------------------
    # LEFT LIST CLICK → PREVIEW
    # ----------------------------
    def show_selected_image(self, item):
            image_path = os.path.join(self.image_folder, item.text())
            pixmap = QPixmap(image_path)

            if not pixmap.isNull():
                self.preview_label.setPixmap(
                    pixmap.scaled(
                        self.preview_label.size(),
                        Qt.KeepAspectRatio,
                        Qt.SmoothTransformation
                    )
                )

    def clear_grid(self):
        while self.grid_layout.count():
            child = self.grid_layout.takeAt(0)
            if child.widget():
                child.widget().deleteLater()
