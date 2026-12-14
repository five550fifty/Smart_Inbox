from PySide6.QtWidgets import (
    QMainWindow,
    QVBoxLayout,
    QPushButton,
    QLabel,
    QTextEdit,
    QSplitter,
    QListWidget,
    QWidget,
    QHBoxLayout,
)
from PySide6.QtCore import Qt


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Main Window")
        self.resize(800, 600)

        self.setup_ui()

        def setup_ui(self):
            central_widget = QWidget()
            self.setCentralWidget(central_widget)
            layout = QHBoxLayout(central_widget)

            splitter = QSplitter(Qt.Horizontal)

            splitter.addWidget(self.create_sidebar())
            splitter.addWidget(self.create_mail_list())
            splitter.addWidget(self.create_mail_view())

            splitter.setSizes([200, 300, 300])

            layout.addWidget(splitter)

            def create_sidebar(self):
                widget = QWidget()
                layout = QVBoxLayout(widget)

                layout.addWidget(QLabel("Smart Inbox"))
                layout.addWidget(QPushButton("+ Add Account"))

                folders = QListWidget()
                folders.addItems(
                    ["All Mails", "Important" "Unread" "Sent" "Spam" "Trash"]
                )
                layout.addWidget(folders)
                return widget

            def create_mail_list(self):
                widget = QWidget()
                layout = QVBoxLayout(widget)

                layout.addWidget(QLabel("Inbox"))

                self.mail_list = QListWidget()

                self.mail_list.addItems(
                    ["Deadline Reminder", "Meeting Invitation", "Project Update"]
                )
                layout.addWidget(self.mail_list)
                return widget

            def create_mail_view(self):
                widget = QWidget()
                layout = QVBoxLayout(widget)

                layout.addWidget(QLabel("Mail View"))
                self.mail_view = QTextEdit()
                layout.addWidget(self.mail_view)

                return widget
