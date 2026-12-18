from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QListWidget,
    QListWidgetItem,
    QLabel,
    QPushButton,
    QTextEdit,
    QSplitter,
)

from app.services.email_services import EmailService


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("My Email App")
        self.resize(1200, 750)

        self.email_service = EmailService()
        self.selected_email = None

        self.setup_ui()
        self.load_emails()

    def setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        layout = QHBoxLayout(central_widget)

        splitter = QSplitter(Qt.Orientation.Horizontal)

        splitter.addWidget(self.create_sidebar())
        splitter.addWidget(self.create_email_list())
        splitter.addWidget(self.create_email_view())

        splitter.setSizes([220, 350, 630])

        layout.addWidget(splitter)

    def create_sidebar(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)

        layout.addWidget(QLabel("My Email App"))
        layout.addWidget(QPushButton("+ Add account"))

        self.folders = QListWidget()

        self.folders.addItems(
            [
                "All inboxes",
                "Important",
                "Unread",
                "Sent",
                "Spam",
                "Trash",
            ]
        )

        self.folders.currentTextChanged.connect(self.load_emails)

        layout.addWidget(self.folders)

        return widget

    def create_email_list(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)

        layout.addWidget(QLabel("Inbox"))

        self.email_list_widget = QListWidget()

        self.email_list_widget.itemClicked.connect(self.open_email)

        layout.addWidget(self.email_list_widget)

        return widget

    def create_email_view(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)

        layout.addWidget(QLabel("Email preview"))

        self.email_content = QTextEdit()
        self.email_content.setReadOnly(True)

        layout.addWidget(self.email_content)

        self.reply_input = QTextEdit()
        self.reply_input.setPlaceholderText("Write your reply...")
        self.reply_input.setMaximumHeight(150)

        layout.addWidget(self.reply_input)

        layout.addWidget(QPushButton("Generate AI reply"))
        layout.addWidget(QPushButton("Send reply"))

        return widget

    def load_emails(self, category="All inboxes"):
        self.email_list_widget.clear()

        self.selected_email = None
        self.email_content.clear()
        self.reply_input.clear()

        if category == "Important":
            emails = self.email_service.get_important_emails()

        elif category == "Unread":
            emails = self.email_service.get_unread_emails()

        elif category == "All inboxes":
            emails = self.email_service.get_all_emails()

        else:
            emails = []

        for email in emails:
            item = QListWidgetItem(f"{email.sender}\n{email.subject}")

            item.setData(Qt.ItemDataRole.UserRole, email.id)

            self.email_list_widget.addItem(item)

    def open_email(self, item):
        email_id = item.data(Qt.ItemDataRole.UserRole)

        email = self.email_service.get_email_by_id(email_id)

        if email is None:
            return

        self.selected_email = email
        email.is_read = True

        self.email_content.setPlainText(
            f"From: {email.sender}\n"
            f"To: {email.recipient}\n"
            f"Subject: {email.subject}\n"
            f"Date: {email.date:%d.%m.%Y %H:%M}\n\n"
            f"{email.body}"
        )

        self.reply_input.clear()
